from typing import Any
import boto3
from braket.aws import AwsDevice, AwsSession
from braket.devices import Devices

__all__ = ["get_device_properties"]


def get_device_properties() -> dict[str, Any]:
    """
    Gets the device properties of Aquila from AWS Braket.
    """
    session = AwsSession(boto_session=boto3.Session())
    device = AwsDevice(Devices.QuEra.Aquila, aws_session=session)
    return device.properties.dict()
