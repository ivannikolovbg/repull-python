from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.pull_listing_from_booking_response_200_channel import PullListingFromBookingResponse200Channel
from ..models.pull_listing_from_booking_response_200_sections_item import PullListingFromBookingResponse200SectionsItem
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="PullListingFromBookingResponse200")



@_attrs_define
class PullListingFromBookingResponse200:
    """ 
        Attributes:
            listing_id (str):  Example: 48213.
            channel (PullListingFromBookingResponse200Channel):
            external_id (str): The Booking.com hotel id. Example: 1234567.
            refreshed_from_channel (bool): True when Booking.com answered and the stored copy was rewritten from it.
            sections (list[PullListingFromBookingResponse200SectionsItem]):  Example: ['details', 'description', 'photos',
                'rooms', 'policies'].
            pulled_at (datetime.datetime):
            next_pull_available_at (datetime.datetime): Earliest time another pull of this listing is accepted.
            min_interval_seconds (int):  Example: 900.
            connection_id (None | str | Unset): The Booking.com property connection the values came from. Example: 4812.
            refresh_error (str | Unset): Present when `refreshedFromChannel` is false: why Booking.com did not answer.
     """

    listing_id: str
    channel: PullListingFromBookingResponse200Channel
    external_id: str
    refreshed_from_channel: bool
    sections: list[PullListingFromBookingResponse200SectionsItem]
    pulled_at: datetime.datetime
    next_pull_available_at: datetime.datetime
    min_interval_seconds: int
    connection_id: None | str | Unset = UNSET
    refresh_error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        listing_id = self.listing_id

        channel = self.channel.value

        external_id = self.external_id

        refreshed_from_channel = self.refreshed_from_channel

        sections = []
        for sections_item_data in self.sections:
            sections_item = sections_item_data.value
            sections.append(sections_item)



        pulled_at = self.pulled_at.isoformat()

        next_pull_available_at = self.next_pull_available_at.isoformat()

        min_interval_seconds = self.min_interval_seconds

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = self.connection_id

        refresh_error = self.refresh_error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "channel": channel,
            "externalId": external_id,
            "refreshedFromChannel": refreshed_from_channel,
            "sections": sections,
            "pulledAt": pulled_at,
            "nextPullAvailableAt": next_pull_available_at,
            "minIntervalSeconds": min_interval_seconds,
        })
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if refresh_error is not UNSET:
            field_dict["refreshError"] = refresh_error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        channel = PullListingFromBookingResponse200Channel(d.pop("channel"))




        external_id = d.pop("externalId")

        refreshed_from_channel = d.pop("refreshedFromChannel")

        sections = []
        _sections = d.pop("sections")
        for sections_item_data in (_sections):
            sections_item = PullListingFromBookingResponse200SectionsItem(sections_item_data)



            sections.append(sections_item)


        pulled_at = isoparse(d.pop("pulledAt"))




        next_pull_available_at = isoparse(d.pop("nextPullAvailableAt"))




        min_interval_seconds = d.pop("minIntervalSeconds")

        def _parse_connection_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connection_id = _parse_connection_id(d.pop("connectionId", UNSET))


        refresh_error = d.pop("refreshError", UNSET)

        pull_listing_from_booking_response_200 = cls(
            listing_id=listing_id,
            channel=channel,
            external_id=external_id,
            refreshed_from_channel=refreshed_from_channel,
            sections=sections,
            pulled_at=pulled_at,
            next_pull_available_at=next_pull_available_at,
            min_interval_seconds=min_interval_seconds,
            connection_id=connection_id,
            refresh_error=refresh_error,
        )


        pull_listing_from_booking_response_200.additional_properties = d
        return pull_listing_from_booking_response_200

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
