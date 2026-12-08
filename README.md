# Lima Camera plugin Princeton


[![License](https://img.shields.io/github/license/esrf-bliss/lima.svg?style=flat)](https://opensource.org/licenses/GPL-3.0)
[![Gitter](https://img.shields.io/gitter/room/esrf-bliss/lima.svg?style=flat)](https://gitter.im/esrf-bliss/LImA)
[![Conda](https://img.shields.io/conda/dn/esrf-bcu/lima-camera-princeton.svg?style=flat)](https://anaconda.org/esrf-bcu)
[![Version](https://img.shields.io/conda/vn/esrf-bcu/lima-camera-princeton.svg?style=flat)](https://anaconda.org/esrf-bcu)
[![Platform](https://img.shields.io/conda/pn/esrf-bcu/lima-camera-princeton.svg?style=flat)](https://anaconda.org/esrf-bcu)

# LImA Princeton Camera Plugin

This is the LImA plugin for the Princeton cameras.

## Install

```
conda create -n princeton -c esrf-bcu -c conda-forge lima-camera-princeton lima-camera-princeton-tango
```

The PICam SDK comes as the `picam-sdk` conda package, a dependency of the plugin.

### Linux host setup (as root, once)

```
# PICam IPC directory
echo "d /var/run/pits 0777 root root" > /etc/tmpfiles.d/picam.conf
systemd-tmpfiles --create /etc/tmpfiles.d/picam.conf
# USB access for all users
echo 'SUBSYSTEM=="usb", ATTR{idVendor}=="0bd7", MODE="0666"' > /etc/udev/rules.d/99-princeton.rules
udevadm control --reload-rules && udevadm trigger
```

### Notes

- Run the server in the **activated** conda environment (sets `GENICAM_ROOT_V2_4`).
- Always run the camera with the same user account: PICam lock files in `/dev/shm`
  and `/var/run/pits` are created with the user umask (or start it with `umask 000`).
- Tango: `LimaCameraType` = `Princeton`; optional `camera_serial` property on the
  Princeton device (empty: first camera found).

# LImA

Lima ( **L** ibrary for **Im** age **A** cquisition) is a project for the unified control of 2D detectors. The aim is to clearly separate hardware specific code from common software configuration and features, like setting standard acquisition parameters (exposure time, external trigger), file saving and image processing.

Lima is a C++ library which can be used with many different cameras. The library also comes with a [Python](http://python.org) binding and provides a [PyTango](http://pytango.readthedocs.io/en/stable/) device server for remote control.

## Documentation

The documentation is available [here](https://lima.blissgarden.org)



