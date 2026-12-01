from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.cancel_reservation_response_200_channel_booking_not_released_on_item import CancelReservationResponse200ChannelBookingNotReleasedOnItem





T = TypeVar("T", bound="CancelReservationResponse200ChannelBooking")



@_attrs_define
class CancelReservationResponse200ChannelBooking:
    """ Only with `scope: "repull"` on a channel booking: what happened on the channels.

        Attributes:
            channel (str | Unset): The booking's own channel, which still holds it: `airbnb`, `booking`, `vrbo`, `tiket`, ….
                Example: vrbo.
            still_on_channel (bool | Unset): The booking is NOT cancelled on its channel. The channel keeps those nights
                closed until it processes the cancellation; then `reservation.cancelled` fires again with `cancelledIn:
                "channel"`.
            released_on (list[str] | Unset): The other channels the nights were reopened on. Example: ['airbnb', 'booking'].
            not_released_on (list[CancelReservationResponse200ChannelBookingNotReleasedOnItem] | Unset): Other channels that
                did not accept the update. Retry with `PUT /v1/availability/{listingId}`.
            note (str | Unset): Present when no other channel was updated: none is connected, or the stay is in the past.
     """

    channel: str | Unset = UNSET
    still_on_channel: bool | Unset = UNSET
    released_on: list[str] | Unset = UNSET
    not_released_on: list[CancelReservationResponse200ChannelBookingNotReleasedOnItem] | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.cancel_reservation_response_200_channel_booking_not_released_on_item import CancelReservationResponse200ChannelBookingNotReleasedOnItem
        channel = self.channel

        still_on_channel = self.still_on_channel

        released_on: list[str] | Unset = UNSET
        if not isinstance(self.released_on, Unset):
            released_on = self.released_on



        not_released_on: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.not_released_on, Unset):
            not_released_on = []
            for not_released_on_item_data in self.not_released_on:
                not_released_on_item = not_released_on_item_data.to_dict()
                not_released_on.append(not_released_on_item)



        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if still_on_channel is not UNSET:
            field_dict["stillOnChannel"] = still_on_channel
        if released_on is not UNSET:
            field_dict["releasedOn"] = released_on
        if not_released_on is not UNSET:
            field_dict["notReleasedOn"] = not_released_on
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.cancel_reservation_response_200_channel_booking_not_released_on_item import CancelReservationResponse200ChannelBookingNotReleasedOnItem
        d = dict(src_dict)
        channel = d.pop("channel", UNSET)

        still_on_channel = d.pop("stillOnChannel", UNSET)

        released_on = cast(list[str], d.pop("releasedOn", UNSET))


        _not_released_on = d.pop("notReleasedOn", UNSET)
        not_released_on: list[CancelReservationResponse200ChannelBookingNotReleasedOnItem] | Unset = UNSET
        if _not_released_on is not UNSET:
            not_released_on = []
            for not_released_on_item_data in _not_released_on:
                not_released_on_item = CancelReservationResponse200ChannelBookingNotReleasedOnItem.from_dict(not_released_on_item_data)



                not_released_on.append(not_released_on_item)


        note = d.pop("note", UNSET)

        cancel_reservation_response_200_channel_booking = cls(
            channel=channel,
            still_on_channel=still_on_channel,
            released_on=released_on,
            not_released_on=not_released_on,
            note=note,
        )


        cancel_reservation_response_200_channel_booking.additional_properties = d
        return cancel_reservation_response_200_channel_booking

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
