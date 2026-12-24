from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.availability_write_result_synced_channels_item_price_refused_code import AvailabilityWriteResultSyncedChannelsItemPriceRefusedCode
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="AvailabilityWriteResultSyncedChannelsItemPriceRefused")



@_attrs_define
class AvailabilityWriteResultSyncedChannelsItemPriceRefused:
    """ The price was NOT sent to this channel because the channel's currency differs from the listing's; availability and
    restrictions were. The response is then `422 currency_mismatch` / `currency_conversion_unavailable`.

        Attributes:
            code (AvailabilityWriteResultSyncedChannelsItemPriceRefusedCode | Unset):
            message (str | Unset):
            listing_currency (str | Unset):  Example: USD.
            channel_currency (str | Unset):  Example: EUR.
            dates (list[datetime.date] | Unset):
     """

    code: AvailabilityWriteResultSyncedChannelsItemPriceRefusedCode | Unset = UNSET
    message: str | Unset = UNSET
    listing_currency: str | Unset = UNSET
    channel_currency: str | Unset = UNSET
    dates: list[datetime.date] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        code: str | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code.value


        message = self.message

        listing_currency = self.listing_currency

        channel_currency = self.channel_currency

        dates: list[str] | Unset = UNSET
        if not isinstance(self.dates, Unset):
            dates = []
            for dates_item_data in self.dates:
                dates_item = dates_item_data.isoformat()
                dates.append(dates_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message
        if listing_currency is not UNSET:
            field_dict["listingCurrency"] = listing_currency
        if channel_currency is not UNSET:
            field_dict["channelCurrency"] = channel_currency
        if dates is not UNSET:
            field_dict["dates"] = dates

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _code = d.pop("code", UNSET)
        code: AvailabilityWriteResultSyncedChannelsItemPriceRefusedCode | Unset
        if isinstance(_code,  Unset):
            code = UNSET
        else:
            code = AvailabilityWriteResultSyncedChannelsItemPriceRefusedCode(_code)




        message = d.pop("message", UNSET)

        listing_currency = d.pop("listingCurrency", UNSET)

        channel_currency = d.pop("channelCurrency", UNSET)

        _dates = d.pop("dates", UNSET)
        dates: list[datetime.date] | Unset = UNSET
        if _dates is not UNSET:
            dates = []
            for dates_item_data in _dates:
                dates_item = isoparse(dates_item_data).date()



                dates.append(dates_item)


        availability_write_result_synced_channels_item_price_refused = cls(
            code=code,
            message=message,
            listing_currency=listing_currency,
            channel_currency=channel_currency,
            dates=dates,
        )


        availability_write_result_synced_channels_item_price_refused.additional_properties = d
        return availability_write_result_synced_channels_item_price_refused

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
