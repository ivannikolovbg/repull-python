from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_airbnb_seamless_entry import ReservationAirbnbSeamlessEntry





T = TypeVar("T", bound="ReservationChannelDetailsAirbnb")



@_attrs_define
class ReservationChannelDetailsAirbnb:
    """ 
        Attributes:
            exclusive_for_airbnb (bool | None): `true` when the booked nights were held for Airbnb by Optimize for Airbnb
                when the booking arrived (closed on every other channel), `false` when they were not, `null` when not known
                (bookings made before Repull recorded it). See https://repull.dev/docs/channels/airbnb-optimize. Example: True.
            seamless_entry (None | ReservationAirbnbSeamlessEntry): Airbnb Seamless Entry for this stay: whether Repull sent
                the stay's door-code access window to Airbnb, so Airbnb shows the guest their code. `null` when Seamless Entry
                was not used for the stay. Never contains a code. See https://repull.dev/docs/channels/airbnb-seamless-entry.
     """

    exclusive_for_airbnb: bool | None
    seamless_entry: None | ReservationAirbnbSeamlessEntry
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_airbnb_seamless_entry import ReservationAirbnbSeamlessEntry
        exclusive_for_airbnb: bool | None
        exclusive_for_airbnb = self.exclusive_for_airbnb

        seamless_entry: dict[str, Any] | None
        if isinstance(self.seamless_entry, ReservationAirbnbSeamlessEntry):
            seamless_entry = self.seamless_entry.to_dict()
        else:
            seamless_entry = self.seamless_entry


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "exclusiveForAirbnb": exclusive_for_airbnb,
            "seamlessEntry": seamless_entry,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_airbnb_seamless_entry import ReservationAirbnbSeamlessEntry
        d = dict(src_dict)
        def _parse_exclusive_for_airbnb(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        exclusive_for_airbnb = _parse_exclusive_for_airbnb(d.pop("exclusiveForAirbnb"))


        def _parse_seamless_entry(data: object) -> None | ReservationAirbnbSeamlessEntry:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seamless_entry_type_1 = ReservationAirbnbSeamlessEntry.from_dict(data)



                return seamless_entry_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationAirbnbSeamlessEntry, data)

        seamless_entry = _parse_seamless_entry(d.pop("seamlessEntry"))


        reservation_channel_details_airbnb = cls(
            exclusive_for_airbnb=exclusive_for_airbnb,
            seamless_entry=seamless_entry,
        )


        reservation_channel_details_airbnb.additional_properties = d
        return reservation_channel_details_airbnb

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
