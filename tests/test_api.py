import json
from datetime import datetime, timedelta

import pytest

from magicmirror import create_app
from magicmirror.config import config


@pytest.fixture()
def app():
    app = create_app()
    app.config.update({
        "TESTING": True,
    })

    yield app

@pytest.fixture()
def client(app):
    return app.test_client()

@pytest.fixture()
def runner(app):
    return app.test_cli_runner()

def test_api_weather_data(client):
    response = client.get("/api/weather_data")
    assert response.status_code == 200
    weather_data = json.loads(response.text)

    api_temp_unit = weather_data["temperature_unit"]
    config_temp_unit = config.temperature_unit
    assert api_temp_unit == f"°{config_temp_unit[0].upper()}", (
        f"'Temperature Unit' mismatch; expected: {config_temp_unit}, got: {api_temp_unit}"
    )

    # what other tests could you do

def test_api_week_days(client):
    response = client.get("/api/week_days")
    assert response.status_code == 200
    now = datetime.now()
    week_data = json.loads(response.text)

    assert len(week_data) == 7

    for offset, day in enumerate(week_data, -3):
        date_offset = now + timedelta(offset)

        correct_day_numerical = date_offset.day
        api_day_numerical = day["DayDate"]
        assert api_day_numerical == correct_day_numerical, (
            f"offset: {offset}; expected: {correct_day_numerical}, got {api_day_numerical}"
        )

        correct_date = date_offset.strftime("%A")
        api_date = day["Day"]
        assert api_date == correct_date, (
            f"offset: {offset}; expected: {correct_date}, got {api_date}"
        )

        correct_date_short = date_offset.strftime("%a")
        api_date_short = day["DayShort"]
        assert api_date_short == correct_date_short, (
            f"offset: {offset}; expected: {correct_date_short}, got {api_date_short}"
        )

def test_api_week_events(client):
    response = client.get("/api/week_events")
    assert response.status_code == 200
    print(response.text)

    #how would you test this without a calendar
    #assert False

def test_api_upcoming_events(client):
    response = client.get("/api/upcoming_events")
    assert response.status_code == 200
    print(response.text)

    #how would you test this without a calendar
    #assert False