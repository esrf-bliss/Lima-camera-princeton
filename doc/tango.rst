.. _lima-tango-princeton:

Princeton Tango device
======================

This is the reference documentation of the Princeton Tango device.

You can also find some useful information about prerequisite/installation/configuration in the :ref:`Princeton camera plugin <camera-princeton>` section.

The LimaCCDs device needs the property ``LimaCameraType`` set to ``Princeton``.
Run the server in the activated conda environment, always with the same user account.

Properties
----------

=============== =============== =============== =========================================================
Property name   Mandatory       Default value   Description
=============== =============== =============== =========================================================
camera_serial   No              ""              Serial number of the camera, empty: first camera found
=============== =============== =============== =========================================================

Attributes
----------

======================= ======= ======================= =========================================================
Attribute name          RW      Type                    Description
======================= ======= ======================= =========================================================
cleaning_until_trigger  rw      DevBoolean              Keep cleaning the sensor while waiting for a trigger
clean_cycles            rw      DevLong                 Number of clean cycles before an exposure
clean_cycles_height     rw      DevLong                 Number of rows per clean cycle
frame_rate              ro      DevFloat                Frame rate computed by the camera (Hz)
readout_time            ro      DevFloat                Readout time computed by the camera (s)
======================= ======= ======================= =========================================================

Commands
--------

======================= =============== ======================= ===========================================
Command name            Arg. in         Arg. out                Description
======================= =============== ======================= ===========================================
Init                    DevVoid         DevVoid                 Do not use
State                   DevVoid         DevLong                 Return the device state
Status                  DevVoid         DevString               Return the device state as a string
getAttrStringValueList  DevString:      DevVarStringArray:      Return the authorized string value list for
                        Attribute name  String value list       a given attribute name
======================= =============== ======================= ===========================================
