import json
import logging

from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


logger = logging.getLogger(__name__)


class GeolocationClient:
    BASE_URL = (
        "https://api.bigdatacloud.net/data/"
        "reverse-geocode-client"
    )
    USER_AGENT = "dummyjson-user-insights/0.1.0"
    TIMEOUT_SECONDS = 10

    def get_country(
        self,
        latitude: float,
        longitude: float,
    ) -> str | None:

        url = (
            f"{self.BASE_URL}"
            f"?latitude={latitude}"
            f"&longitude={longitude}"
        )

        request = Request(
            url,
            headers={
                "Accept": "application/json",
                "User-Agent": self.USER_AGENT,
            },
        )

        try:
            with urlopen(
                request,
                timeout=self.TIMEOUT_SECONDS,
            ) as response:
                data = json.load(response)

        except HTTPError as exc:
            raise RuntimeError(
                f"Geolocation API returned HTTP {exc.code}"
            ) from exc

        except URLError as exc:
            raise RuntimeError(
                "Failed to connect to geolocation API"
            ) from exc

        country = data.get("countryName")

        if not isinstance(country, str):
            raise RuntimeError(
                "Country name not found in API response"
            )

        if not country.strip():
            logger.warning(
                "Geolocation API returned an empty country name "
                "for latitude=%s, longitude=%s",
                latitude,
                longitude,
            )
            return None

        return country