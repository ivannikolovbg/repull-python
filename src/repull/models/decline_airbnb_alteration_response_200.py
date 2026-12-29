from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.decline_airbnb_alteration_response_200_status import DeclineAirbnbAlterationResponse200Status
from typing import cast






T = TypeVar("T", bound="DeclineAirbnbAlterationResponse200")



@_attrs_define
class DeclineAirbnbAlterationResponse200:
    """ 
        Attributes:
            alteration_id (str): Airbnb alteration id (the `{id}` you sent). Example: 1298311.
            status (DeclineAirbnbAlterationResponse200Status): The alteration's status after the answer. Example: declined.
            reservation_id (None | str): Repull reservation id the alteration belongs to. Example: 500123.
     """

    alteration_id: str
    status: DeclineAirbnbAlterationResponse200Status
    reservation_id: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        alteration_id = self.alteration_id

        status = self.status.value

        reservation_id: None | str
        reservation_id = self.reservation_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "alterationId": alteration_id,
            "status": status,
            "reservationId": reservation_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alteration_id = d.pop("alterationId")

        status = DeclineAirbnbAlterationResponse200Status(d.pop("status"))




        def _parse_reservation_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reservation_id = _parse_reservation_id(d.pop("reservationId"))


        decline_airbnb_alteration_response_200 = cls(
            alteration_id=alteration_id,
            status=status,
            reservation_id=reservation_id,
        )


        decline_airbnb_alteration_response_200.additional_properties = d
        return decline_airbnb_alteration_response_200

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
