"""Check that every message can be created and serialized from Python."""

from pathlib import Path

from marine_sensor_msgs import msg
import pytest
from rclpy.serialization import deserialize_message, serialize_message

MSG_DIR = Path(__file__).parents[1] / "msg"
MSG_NAMES = sorted(path.stem for path in MSG_DIR.glob("*.msg"))


@pytest.mark.parametrize("name", MSG_NAMES)
def test_round_trip(name):
    msg_type = getattr(msg, name)
    original = msg_type()
    assert deserialize_message(serialize_message(original), msg_type) == original
