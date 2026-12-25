from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.listing_publish_booking_accepted_channel import ListingPublishBookingAcceptedChannel
from ..models.listing_publish_booking_accepted_status import ListingPublishBookingAcceptedStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="ListingPublishBookingAccepted")



@_attrs_define
class ListingPublishBookingAccepted:
    """ The publish is running in the background. Its result appears on `GET /v1/listings/{id}/publish-status` → booking
    channel → `lastPublish`, with this `publishId`.

        Attributes:
            listing_id (str):
            channel (ListingPublishBookingAcceptedChannel):
            publish_id (str):  Example: bp_3f2a9c0e1b7d4a6f8e5c2b1a0d9f8e7c.
            status (ListingPublishBookingAcceptedStatus):
            status_url (str):  Example: /v1/listings/43939/publish-status.
            already_running (bool | Unset): True when a publish of this listing was already running: this is its id, and no
                second publish was started.
            started_at (datetime.datetime | None | Unset):
            hotel_id (None | str | Unset): The Booking.com property being published into.
     """

    listing_id: str
    channel: ListingPublishBookingAcceptedChannel
    publish_id: str
    status: ListingPublishBookingAcceptedStatus
    status_url: str
    already_running: bool | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    hotel_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        channel = self.channel.value

        publish_id = self.publish_id

        status = self.status.value

        status_url = self.status_url

        already_running = self.already_running

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        hotel_id: None | str | Unset
        if isinstance(self.hotel_id, Unset):
            hotel_id = UNSET
        else:
            hotel_id = self.hotel_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "channel": channel,
            "publishId": publish_id,
            "status": status,
            "statusUrl": status_url,
        })
        if already_running is not UNSET:
            field_dict["alreadyRunning"] = already_running
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if hotel_id is not UNSET:
            field_dict["hotelId"] = hotel_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        channel = ListingPublishBookingAcceptedChannel(d.pop("channel"))




        publish_id = d.pop("publishId")

        status = ListingPublishBookingAcceptedStatus(d.pop("status"))




        status_url = d.pop("statusUrl")

        already_running = d.pop("alreadyRunning", UNSET)

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = isoparse(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("startedAt", UNSET))


        def _parse_hotel_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hotel_id = _parse_hotel_id(d.pop("hotelId", UNSET))


        listing_publish_booking_accepted = cls(
            listing_id=listing_id,
            channel=channel,
            publish_id=publish_id,
            status=status,
            status_url=status_url,
            already_running=already_running,
            started_at=started_at,
            hotel_id=hotel_id,
        )


        listing_publish_booking_accepted.additional_properties = d
        return listing_publish_booking_accepted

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
