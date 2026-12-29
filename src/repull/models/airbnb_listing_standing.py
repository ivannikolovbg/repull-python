from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="AirbnbListingStanding")



@_attrs_define
class AirbnbListingStanding:
    """ The listing's standing on Airbnb: Guest Favorite, its quality score, and whether its primary host is a Superhost —
    as Airbnb last reported them, kept current on import, refresh (`POST /v1/listings/{id}/pull/airbnb`) and Airbnb's
    listing webhook. A value Airbnb has not given is `null` (unknown), never `false`. Filter on it with
    `?guest_favorite=true|false` on `GET /v1/listings` and `GET /v1/properties`.

        Attributes:
            is_guest_favorite (bool | None): Airbnb's Guest Favorite badge.
            quality_percentage (float | None): Airbnb's listing quality score, 0–100. Example: 33.
            quality_state (None | str): Airbnb's quality-standards state, e.g. `GOOD`, `EDUCATE`, `AT_RISK`. Example:
                EDUCATE.
            is_superhost (bool | None): Whether the listing's primary host (else its owner) is a Superhost. Each host's own
                flag is `airbnbAccess.accounts[].isSuperhost`.
     """

    is_guest_favorite: bool | None
    quality_percentage: float | None
    quality_state: None | str
    is_superhost: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        is_guest_favorite: bool | None
        is_guest_favorite = self.is_guest_favorite

        quality_percentage: float | None
        quality_percentage = self.quality_percentage

        quality_state: None | str
        quality_state = self.quality_state

        is_superhost: bool | None
        is_superhost = self.is_superhost


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "isGuestFavorite": is_guest_favorite,
            "qualityPercentage": quality_percentage,
            "qualityState": quality_state,
            "isSuperhost": is_superhost,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_is_guest_favorite(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_guest_favorite = _parse_is_guest_favorite(d.pop("isGuestFavorite"))


        def _parse_quality_percentage(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        quality_percentage = _parse_quality_percentage(d.pop("qualityPercentage"))


        def _parse_quality_state(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        quality_state = _parse_quality_state(d.pop("qualityState"))


        def _parse_is_superhost(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_superhost = _parse_is_superhost(d.pop("isSuperhost"))


        airbnb_listing_standing = cls(
            is_guest_favorite=is_guest_favorite,
            quality_percentage=quality_percentage,
            quality_state=quality_state,
            is_superhost=is_superhost,
        )


        airbnb_listing_standing.additional_properties = d
        return airbnb_listing_standing

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
