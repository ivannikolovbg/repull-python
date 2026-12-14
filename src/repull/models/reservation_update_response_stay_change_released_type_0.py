from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReservationUpdateResponseStayChangeReleasedType0")



@_attrs_define
class ReservationUpdateResponseStayChangeReleasedType0:
    """ A no-show or a cancel for an invalid card frees the nights: where they were reopened. `null` when no nights changed.

        Attributes:
            released_on (list[str] | Unset): Your other channels the nights were reopened on. Example: ['airbnb', 'vrbo'].
            not_released_on (list[str] | Unset): Channels that did not accept the update. Retry with `PUT
                /v1/availability/{listingId}`.
     """

    released_on: list[str] | Unset = UNSET
    not_released_on: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        released_on: list[str] | Unset = UNSET
        if not isinstance(self.released_on, Unset):
            released_on = self.released_on



        not_released_on: list[str] | Unset = UNSET
        if not isinstance(self.not_released_on, Unset):
            not_released_on = self.not_released_on




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if released_on is not UNSET:
            field_dict["releasedOn"] = released_on
        if not_released_on is not UNSET:
            field_dict["notReleasedOn"] = not_released_on

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        released_on = cast(list[str], d.pop("releasedOn", UNSET))


        not_released_on = cast(list[str], d.pop("notReleasedOn", UNSET))


        reservation_update_response_stay_change_released_type_0 = cls(
            released_on=released_on,
            not_released_on=not_released_on,
        )


        reservation_update_response_stay_change_released_type_0.additional_properties = d
        return reservation_update_response_stay_change_released_type_0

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
