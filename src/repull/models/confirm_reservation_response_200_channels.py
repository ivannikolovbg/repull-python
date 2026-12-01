from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.confirm_reservation_response_200_channels_not_closed_on_item import ConfirmReservationResponse200ChannelsNotClosedOnItem





T = TypeVar("T", bound="ConfirmReservationResponse200Channels")



@_attrs_define
class ConfirmReservationResponse200Channels:
    """ Where the nights were closed again.

        Attributes:
            closed_on (list[str] | Unset): Channels that accepted the update. Example: ['airbnb', 'booking', 'vrbo'].
            not_closed_on (list[ConfirmReservationResponse200ChannelsNotClosedOnItem] | Unset): Channels that did not accept
                the update. Retry with `PUT /v1/availability/{listingId}`.
            note (str | Unset): Present when no channel was updated: none is connected, or the stay is in the past.
     """

    closed_on: list[str] | Unset = UNSET
    not_closed_on: list[ConfirmReservationResponse200ChannelsNotClosedOnItem] | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.confirm_reservation_response_200_channels_not_closed_on_item import ConfirmReservationResponse200ChannelsNotClosedOnItem
        closed_on: list[str] | Unset = UNSET
        if not isinstance(self.closed_on, Unset):
            closed_on = self.closed_on



        not_closed_on: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.not_closed_on, Unset):
            not_closed_on = []
            for not_closed_on_item_data in self.not_closed_on:
                not_closed_on_item = not_closed_on_item_data.to_dict()
                not_closed_on.append(not_closed_on_item)



        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if closed_on is not UNSET:
            field_dict["closedOn"] = closed_on
        if not_closed_on is not UNSET:
            field_dict["notClosedOn"] = not_closed_on
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.confirm_reservation_response_200_channels_not_closed_on_item import ConfirmReservationResponse200ChannelsNotClosedOnItem
        d = dict(src_dict)
        closed_on = cast(list[str], d.pop("closedOn", UNSET))


        _not_closed_on = d.pop("notClosedOn", UNSET)
        not_closed_on: list[ConfirmReservationResponse200ChannelsNotClosedOnItem] | Unset = UNSET
        if _not_closed_on is not UNSET:
            not_closed_on = []
            for not_closed_on_item_data in _not_closed_on:
                not_closed_on_item = ConfirmReservationResponse200ChannelsNotClosedOnItem.from_dict(not_closed_on_item_data)



                not_closed_on.append(not_closed_on_item)


        note = d.pop("note", UNSET)

        confirm_reservation_response_200_channels = cls(
            closed_on=closed_on,
            not_closed_on=not_closed_on,
            note=note,
        )


        confirm_reservation_response_200_channels.additional_properties = d
        return confirm_reservation_response_200_channels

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
