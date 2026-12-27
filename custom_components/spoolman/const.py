"""Constants for the spoolman integration."""

DOMAIN = "spoolman"
DEFAULT_NAME = "Spoolman"
SPOOLMAN_INFO_PROPERTY = "spoolman_info"

CONF_URL = "spoolman_url"
CONF_SHOW_ARCHIVED = "show_archived"
CONF_UPDATE_INTERVAL = "update-interval"
CONF_CREATE_AREAS = "create_areas"
CONF_NOTIFICATION_THRESHOLD_INFO = "notification_threshold_info"
CONF_NOTIFICATION_THRESHOLD_WARNING = "notification_threshold_warning"
CONF_NOTIFICATION_THRESHOLD_CRITICAL = "notification_threshold_critical"

# Older versions wrote entity pictures here, where HA serves them under
# /local/ without authentication. Removed on setup, see _remove_legacy_images.
LEGACY_IMAGE_PATH = "www/spoolman_images"
DEFAULT_SPOOL_COLOR_HEX = "FFFFFF"

EVENT_THRESHOLD_EXCEEDED = "spoolman_spool_threshold_exceeded"

NOTIFICATION_THRESHOLDS = {"critical": 95, "warning": 75, "info": 50}
SPOOLMAN_API_WRAPPER = "spoolman_api_wrapper"

CONF_KLIPPER_POWER_ENTITY = "klipper_power_entity"
KLIPPER_URL = "klipper_url"
KLIPPER_URL_DESC = "klipper_url_desc"

SPOOLMAN_PATCH_SPOOL_SERVICENAME = "patch_spool"
SPOOLMAN_USE_SPOOL_FILAMENT_SERVICENAME = "use_spool_filament"
