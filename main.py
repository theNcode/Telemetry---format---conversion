import json
from datetime import datetime, timezone


def iso_to_epoch_millis(iso_time):
    """
    Convert ISO timestamp to milliseconds since epoch
    """
    dt = datetime.strptime(iso_time, "%Y-%m-%dT%H:%M:%SZ")
    dt = dt.replace(tzinfo=timezone.utc)
    return int(dt.timestamp() * 1000)


# IMPLEMENT
def convertFromFormat1(jsonObject):

    return {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": iso_to_epoch_millis(jsonObject["timestamp"]),
        "location": {
            "latitude": jsonObject["location"]["latitude"],
            "longitude": jsonObject["location"]["longitude"]
        },
        "metrics": {
            "cpu": jsonObject["metrics"]["cpu"],
            "memory": jsonObject["metrics"]["memory"]
        }
    }


# IMPLEMENT
def convertFromFormat2(jsonObject):

    return {
        "deviceID": jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp": iso_to_epoch_millis(jsonObject["eventTime"]),
        "location": {
            "latitude": jsonObject["geo"]["lat"],
            "longitude": jsonObject["geo"]["lon"]
        },
        "metrics": {
            "cpu": jsonObject["system"]["cpuUsage"],
            "memory": jsonObject["system"]["memoryUsage"]
        }
    }


# TEST RUNNER
if __name__ == "__main__":

    with open("data-1.json") as f:
        data1 = json.load(f)

    with open("data-2.json") as f:
        data2 = json.load(f)

    with open("data-result.json") as f:
        expected = json.load(f)

    result1 = convertFromFormat1(data1)
    result2 = convertFromFormat2(data2)

    assert result1 == expected, "Format 1 conversion failed"
    assert result2 == expected, "Format 2 conversion failed"

    print("All tests passed successfully!")