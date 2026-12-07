"""Constants for the Grünbeck Cloud integration."""
from datetime import timedelta
from typing import Final

import voluptuous as vol

DOMAIN: Final = "gruenbeck_cloud"
NAME: Final = "Grünbeck Cloud"
COORDINATOR: Final = "coordinator"
MANUFACTURER: Final = "Grünbeck Wasseraufbereitung GmbH"

# Configuration parameter
CONF_DEVICE_ID: Final = "device_id"

# Options
CONF_SCAN_INTERVAL: Final = "scan_interval"  # minutes
CONF_REALTIME_INTERVAL: Final = "realtime_interval"  # minutes, 0 = disabled
CONF_PARAMETER_INTERVAL: Final = "parameter_interval"  # hours

DEFAULT_SCAN_INTERVAL: Final = 5
DEFAULT_REALTIME_INTERVAL: Final = 5
DEFAULT_PARAMETER_INTERVAL: Final = 1

# Realtime ("SD") sessions keep the device controller busy streaming data.
# After enter + refresh the device sends one "CurrSlow" message (counters)
# and then a "Current" message (flow, residual capacity) every second.
# Leave as soon as both types arrived. Without data after REALTIME_TIMEOUT the
# WebSocket is reconnected and the session retried once.
REALTIME_MESSAGE_TYPES: Final = frozenset({"CurrSlow", "Current"})
REALTIME_TIMEOUT: Final = timedelta(seconds=10)
# Realtime sessions run within the status update; tolerate scheduler jitter.
REALTIME_INTERVAL_TOLERANCE: Final = timedelta(seconds=30)
# The WebSocket stays open between sessions; its access token is valid for
# one hour, so renew the connection before that.
REALTIME_RECONNECT_AFTER: Final = timedelta(minutes=55)

# Custom Unit of Measurement
UNIT_OF_DH: Final = "°dH"
UNIT_OF_MA_MIN: Final = "mAmin"
UNIT_OF_L_IMP: Final = "l/Imp"
UNIT_OF_M3_X_DH: Final = "m³x°dH"
UNIT_OF_L_HOUR: Final = "l/h"

# Services
SERVICE_UPDATE_DEVICE_PARAMETERS: Final = "change_settings"
SERVICE_PARAM_PARAMETER: Final = "parameter"
SERVICE_PARAM_VALUE: Final = "value"
SERVICE_UPDATE_DEVICE_PARAMETERS_SCHEMA = vol.Schema(
    {
        vol.Required(SERVICE_PARAM_PARAMETER): str,
        vol.Required(SERVICE_PARAM_VALUE): vol.Any(str, int),
    }
)
SERVICE_GET_SALT_MEASUREMENTS: Final = "get_device_salt_measurements"
SERVICE_GET_WATER_MEASUREMENTS: Final = "get_device_water_measurements"
SERVICE_REGENERATE: Final = "regenerate"
