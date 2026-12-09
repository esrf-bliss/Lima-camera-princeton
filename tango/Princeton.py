############################################################################
# This file is part of LImA, a Library for Image Acquisition
#
# Copyright (C) : 2009-2021
# European Synchrotron Radiation Facility
# BP 220, Grenoble 38043
# FRANCE
#
# This is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3 of the License, or
# (at your option) any later version.
#
# This software is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program; if not, see <http://www.gnu.org/licenses/>.
############################################################################
#=============================================================================
#
# file :        Princeton.py
#
# description : Python source for the Princeton and its commands.
#                The class is derived from Device. It represents the
#                CORBA servant object which will be accessed from the
#                network. All commands which can be executed on the
#                Pilatus are implemented in this file.
#
# project :     TANGO Device Server
#
# copyleft :    European Synchrotron Radiation Facility
#               BP 220, Grenoble 38043
#               FRANCE
#
#=============================================================================
#         (c) - Bliss - ESRF
#=============================================================================
#
from tango import AttrWriteType, DevState
from tango.server import Device, attribute, command, device_property

from lima import core
from lima import princeton as PrincetonAcq
from lima.server import AttrHelper


def _iface(self):
    return _PrincetonInterface


def _attr(name, dtype, access, doc, unit=""):
    fget, fset = AttrHelper.make_fget_fset(name, _iface)
    return attribute(name=name, dtype=dtype, access=access, unit=unit, doc=doc,
                     fget=fget,
                     fset=fset if access == AttrWriteType.READ_WRITE else None)


class Princeton(Device):

    core.DEB_CLASS(core.DebModule.DebModApplication, 'LimaCCDs')

    camera_serial = device_property(dtype=str, default_value="")

#------------------------------------------------------------------
#    Device initialization
#------------------------------------------------------------------
    @core.DEB_MEMBER_FUNCT
    def init_device(self):
        Device.init_device(self)
        self.set_state(DevState.ON)

#------------------------------------------------------------------
#    getAttrStringValueList command:
#
#    Description: return a list of authorized values if any
#    argout: DevVarStringArray
#------------------------------------------------------------------
    @command(dtype_in=str, dtype_out=(str,))
    @core.DEB_MEMBER_FUNCT
    def getAttrStringValueList(self, attr_name):
        #use AttrHelper
        return AttrHelper.get_attr_string_value_list(self, attr_name)

#------------------------------------------------------------------
#    Attributes
#------------------------------------------------------------------
    cleaning_until_trigger = _attr(
        "cleaning_until_trigger", bool, AttrWriteType.READ_WRITE,
        "keep cleaning the sensor while waiting for a trigger")
    clean_cycles = _attr(
        "clean_cycles", "DevLong", AttrWriteType.READ_WRITE,
        "number of clean cycles before an exposure")
    clean_cycles_height = _attr(
        "clean_cycles_height", "DevLong", AttrWriteType.READ_WRITE,
        "number of rows per clean cycle")
    frame_rate = _attr(
        "frame_rate", "DevFloat", AttrWriteType.READ,
        "frame rate computed by the camera", unit="Hz")
    readout_time = _attr(
        "readout_time", "DevFloat", AttrWriteType.READ,
        "readout time computed by the camera", unit="s")

#----------------------------------------------------------------------------
# Plugins
#----------------------------------------------------------------------------
_PrincetonInterface = None

def get_control(camera_serial="") :
    global _PrincetonInterface
    if _PrincetonInterface is None:
        _PrincetonInterface = PrincetonAcq.Interface(camera_serial)
    return core.CtControl(_PrincetonInterface)

def get_tango_specific_class_n_device():
    return Princeton.TangoClassClass, Princeton
