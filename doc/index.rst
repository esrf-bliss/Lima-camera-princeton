.. _camera-princeton:

Princeton
---------

.. image:: PIXIS-CCD-camera.png

Introduction
````````````

Princeton's camera are often use for Spectroscopy.

This Lima module has been tested with:

    - Pixis 100 and 400.

This module was tested with **PiCam 5.x**. You can get it
.. _Latest: ftp://ftp.piacton.com/Public/Software/Official/PICam/PICam%20Install.exe

Documentation can be found
.. _Doc: https://www.princetoninstruments.com/products/software-family/pi-cam

Installation & Module configuration
````````````````````````````````````

Install the plugin and its Tango server with conda, the PICam SDK comes as the
``picam-sdk`` package:

.. code-block:: sh

  conda create -n princeton -c esrf-bcu -c conda-forge lima-camera-princeton lima-camera-princeton-tango

On Linux, as root, once per host:

.. code-block:: sh

  # PICam IPC directory
  echo "d /var/run/pits 0777 root root" > /etc/tmpfiles.d/picam.conf
  systemd-tmpfiles --create /etc/tmpfiles.d/picam.conf
  # USB access for all users
  echo 'SUBSYSTEM=="usb", ATTR{idVendor}=="0bd7", MODE="0666"' > /etc/udev/rules.d/99-princeton.rules
  udevadm control --reload-rules && udevadm trigger

Notes:

- run the server in the **activated** conda environment (sets ``GENICAM_ROOT_V2_4``);
- always run the camera with the same user account: PICam lock files in ``/dev/shm``
  and ``/var/run/pits`` are created with the user umask (or start it with ``umask 000``);
- Tango: ``LimaCameraType`` = ``Princeton``, optional ``camera_serial`` property on the
  Princeton device (empty: first camera found).

To build from source, follow :ref:`build_installation`, with CMake add ``-DLIMACAMERA_PRINCETON=true``.

Initialisation and Capabilities
```````````````````````````````

Implementing a new plugin for new detector is driven by the LIMA framework but the developer has some freedoms to choose which standard and specific features will be made available. This section is supposed to give you the correct information regarding how the camera is exported within the LIMA framework.

Interface initialisation
........................

.. cpp:namespace-push:: lima::princeton

The interface will be initialized within the :cpp:class:`Interface` object.
The :cpp:func:`Interface` constructor takes an optional serial parameter.

If serial parameter is left empty, the plugin will open the first camera founded.


Small example showing possible ways to initialize:

.. code-block:: python

  from lima import princeton

  interface = princeton.Interface("")
  
.. cpp:namespace-pop

Standard capabilities
.....................

This plugin has been implemented in respect of the mandatory
capabilites but with some limitations which are due to the camera and
SDK features. Only restriction on capabilities are documented here.

* HwDetInfo

  Only support Bpp16 Images.

* HwSync

  No restriction, plugin should offer all trigger mode available for the camera.

Optional capabilites
....................

None

How to use
``````````
This is a python code example for a simple test:

.. code-block:: python

  import time
  from lima import core, princeton

  hwint = princeton.Interface("")
  ct = core.CtControl(hwint)

  acq = ct.acquisition()

  # set and test an acquisition
  #

  # setting new file parameters and autosaving mode
  saving=ct.saving()

  pars=saving.getParameters()
  pars.directory='/buffer/lcb18012/opisg/test_lima'
  pars.prefix='test1_'
  pars.suffix='.edf'
  pars.fileFormat=core.CtSaving.TIFF
  pars.savingMode=core.CtSaving.AutoFrame
  saving.setParameters(pars)

  # now ask for 2 sec. exposure and 10 frames
  acq.setAcqExpoTime(2)
  acq.setAcqNbFrames(10)

  ct.prepareAcq()
  ct.startAcq()

  # wait for last image (#9) ready
  lastimg = ct.getStatus().ImageCounters.LastImageReady
  while lastimg !=9:
    time.sleep(1)
    lastimg = ct.getStatus().ImageCounters.LastImageReady

  # read the first image
  im0 = ct.ReadImage(0)
