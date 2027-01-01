"""Check that every message can be created and serialized from Python."""

import os
from pathlib import Path

from marine_acoustic_msgs import msg
import pytest
from rclpy.serialization import deserialize_message, serialize_message

MSG_DIR = Path(__file__).parents[1] / "msg"
MSG_NAMES = sorted(path.stem for path in MSG_DIR.glob("*.msg"))


@pytest.mark.parametrize("name", MSG_NAMES)
def test_round_trip(name, request):
    if name == "Dvl" and os.environ.get("ROS_DISTRO") in ("lyrical", "rolling"):
        # Dvl.range hides the Python builtin in the generated constructor.
        # Remove this once https://github.com/ros2/rosidl_python/issues/275 is fixed.
        request.applymarker(pytest.mark.xfail(raises=TypeError, strict=False))

    msg_type = getattr(msg, name)
    original = msg_type()
    assert deserialize_message(serialize_message(original), msg_type) == original
