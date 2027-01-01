sip_config = {
    "ice_config": {
        "iceGatheringTimeout": 1000,
        "iceCandidatePoolSize": 0,
        "iceTransportPolicy": "all",
        "iceServers": [
            {
                "urls": ["stun:stun.l.google.com:19302"]
            }
        ],
        "rtcpMuxPolicy": "require"
    },
    "outgoingRingtoneUrl": "/sip_core_files/ringback-tone.mp3",
    "incomingRingtoneUrl": "/sip_core_files/ring-tone.mp3",
    # "auto" (default), "metadata" or "none". Use "none" to skip downloading
    # the ringtones on every page load, at the cost of a short delay before
    # the first ring.
    "ringtone_preload": "auto",
    "backup_user": {
        "ha_username": "myuser",
        "extension": "100",
        "password": "1234"
    },
    "users": [
        {
            "ha_username": "jordy",
            "extension": "101",
            "password": "1234"
        },
        {
            "ha_username": "alice",
            "extension": "102",
            "password": "1234",
            "overrides": {
                "auto_open": True
            }
        }
    ],
    "sip_video": False,
    # Global auto-answer default. Can also be overridden per user (via
    # `users[].auto_answer` or `users[].overrides.auto_answer`) or per calling
    # extension under `popup_config.extensions.<ext>.auto_answer`.
    "auto_answer": False,
    # When True, automatically answer incoming calls carrying standard intercom
    # SIP headers (Call-Info: ...;answer-after=0, Alert-Info auto-answer/intercom,
    # or RFC 5373 Answer-Mode: Auto). Can also be set per user under `overrides`.
    "auto_answer_headers": False,
    "popup_config": {
        "auto_open": True,
        "large": False,
        "hide_header_button": False,
        "hide_dialog_header_buttons": False,
        "buttons": [
            {
                "label": "Open Door",
                "icon": "mdi:door-open",
                "type": "dtmf",
                "data": "1"
            },
            {
                "label": "Switch lights",
                "icon": "mdi:lightbulb",
                "type": "service_call",
                "data": {
                    "domain": "light",
                    "service": "toggle",
                    "entity_id": "light.bedroom_lights"
                }
            }
        ],
        "extensions": {
            "008": {
                "name": "Bob"
            },
            "8001": {
                "name": "Doorbell",
                "camera_entity": "camera.doorbell"
            }
        }
    }
}
