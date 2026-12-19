from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.vrbo_channel_availability_channel import VrboChannelAvailabilityChannel
from ..models.vrbo_channel_availability_source import VrboChannelAvailabilitySource
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.property_availability_coverage import PropertyAvailabilityCoverage
  from ..models.vrbo_channel_availability_channel_data import VrboChannelAvailabilityChannelData
  from ..models.vrbo_channel_availability_days_item import VrboChannelAvailabilityDaysItem





T = TypeVar("T", bound="VrboChannelAvailability")



@_attrs_define
class VrboChannelAvailability:
    """ `GET /v1/availability/{propertyId}?source=channel` on a Vrbo listing: Vrbo's calendar, read live (one Vrbo read for
    the window).

        Attributes:
            property_id (str):  Example: 50652.
            source (VrboChannelAvailabilitySource):
            channel (VrboChannelAvailabilityChannel):
            vrbo_listing_number (str):  Example: 5608138.
            days (list[VrboChannelAvailabilityDaysItem]):
            coverage (PropertyAvailabilityCoverage): How much of the requested window we actually hold calendar data for.
                Read this before treating an absent date as bookable — absence means "no data", not "available".
            currency (None | str | Unset):  Example: USD.
            warning (str | Unset):
            channel_data (VrboChannelAvailabilityChannelData | Unset): Only with `include=channel_data`: Vrbo's answer
                (`vrbo`).
     """

    property_id: str
    source: VrboChannelAvailabilitySource
    channel: VrboChannelAvailabilityChannel
    vrbo_listing_number: str
    days: list[VrboChannelAvailabilityDaysItem]
    coverage: PropertyAvailabilityCoverage
    currency: None | str | Unset = UNSET
    warning: str | Unset = UNSET
    channel_data: VrboChannelAvailabilityChannelData | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.property_availability_coverage import PropertyAvailabilityCoverage
        from ..models.vrbo_channel_availability_channel_data import VrboChannelAvailabilityChannelData
        from ..models.vrbo_channel_availability_days_item import VrboChannelAvailabilityDaysItem
        property_id = self.property_id

        source = self.source.value

        channel = self.channel.value

        vrbo_listing_number = self.vrbo_listing_number

        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)



        coverage = self.coverage.to_dict()

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        warning = self.warning

        channel_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.channel_data, Unset):
            channel_data = self.channel_data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "propertyId": property_id,
            "source": source,
            "channel": channel,
            "vrboListingNumber": vrbo_listing_number,
            "days": days,
            "coverage": coverage,
        })
        if currency is not UNSET:
            field_dict["currency"] = currency
        if warning is not UNSET:
            field_dict["warning"] = warning
        if channel_data is not UNSET:
            field_dict["channelData"] = channel_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.property_availability_coverage import PropertyAvailabilityCoverage
        from ..models.vrbo_channel_availability_channel_data import VrboChannelAvailabilityChannelData
        from ..models.vrbo_channel_availability_days_item import VrboChannelAvailabilityDaysItem
        d = dict(src_dict)
        property_id = d.pop("propertyId")

        source = VrboChannelAvailabilitySource(d.pop("source"))




        channel = VrboChannelAvailabilityChannel(d.pop("channel"))




        vrbo_listing_number = d.pop("vrboListingNumber")

        days = []
        _days = d.pop("days")
        for days_item_data in (_days):
            days_item = VrboChannelAvailabilityDaysItem.from_dict(days_item_data)



            days.append(days_item)


        coverage = PropertyAvailabilityCoverage.from_dict(d.pop("coverage"))




        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        warning = d.pop("warning", UNSET)

        _channel_data = d.pop("channelData", UNSET)
        channel_data: VrboChannelAvailabilityChannelData | Unset
        if isinstance(_channel_data,  Unset):
            channel_data = UNSET
        else:
            channel_data = VrboChannelAvailabilityChannelData.from_dict(_channel_data)




        vrbo_channel_availability = cls(
            property_id=property_id,
            source=source,
            channel=channel,
            vrbo_listing_number=vrbo_listing_number,
            days=days,
            coverage=coverage,
            currency=currency,
            warning=warning,
            channel_data=channel_data,
        )


        vrbo_channel_availability.additional_properties = d
        return vrbo_channel_availability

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
