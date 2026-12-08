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
This camera device has no attribute.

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
