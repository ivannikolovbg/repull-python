from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.availability_write_result_synced_channels_item_skip_reason import AvailabilityWriteResultSyncedChannelsItemSkipReason
from ..models.availability_write_result_synced_channels_item_status import AvailabilityWriteResultSyncedChannelsItemStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.availability_write_result_synced_channels_item_price_refused import AvailabilityWriteResultSyncedChannelsItemPriceRefused





T = TypeVar("T", bound="AvailabilityWriteResultSyncedChannelsItem")



@_attrs_define
class AvailabilityWriteResultSyncedChannelsItem:
    """ 
        Attributes:
            listing_id (str | Unset):
            channel (str | Unset): `airbnb`, `booking`, `vrbo`, or another connected channel. Example: booking.
            channel_listing_id (None | str | Unset): The channel's own id for the listing or room.
            status (AvailabilityWriteResultSyncedChannelsItemStatus | Unset): `accepted`: the channel took the write in this
                request. `queued` (Vrbo and Expedia): the change is on its way and is read back or pushed shortly after; for
                Vrbo, `GET /v1/listings/{id}/calendar-sync` shows the outcome. `failed`: the channel refused the push; see
                `error`. `skipped`: a connected PMS (Guesty, Hostaway, …) the write was not sent to; `skipReason` and `error`
                say why. Not counted in `attempted` or `failed`.
            error (None | str | Unset):
            auth_error (bool | Unset): True when the channel's authorization has expired: reconnect, don't retry.
            skip_reason (AvailabilityWriteResultSyncedChannelsItemSkipReason | Unset): `skipped` only.
                `pms_write_policy_off`: the PMS connection's calendar write policy is off for what the write set (turn it on
                with `PATCH /v1/connect/{provider}/write-policy`). `pms_calendar_write_unsupported`: the PMS's API takes no
                calendar changes. `pms_link_inactive`: the listing is inactive (archived or unlisted) in the PMS.
            currency (str | Unset): FX conversion on: the channel's currency the price was sent in. Absent when no
                conversion happened. Example: EUR.
            source_currency (str | Unset): FX conversion on: the listing's currency the price was set in. Example: USD.
            fx_rate (float | Unset): Units of `currency` per 1 `sourceCurrency` — the ECB euro reference rate used, before
                the markup. Example: 0.961538.
            fx_rate_date (datetime.date | Unset): The ECB reference date of `fxRate`. Example: 2026-12-23.
            fx_markup_pct (float | Unset): Percent added on top of the converted price (`fx.markupPct`).
            price_refused (AvailabilityWriteResultSyncedChannelsItemPriceRefused | Unset): The price was NOT sent to this
                channel because the channel's currency differs from the listing's; availability and restrictions were. The
                response is then `422 currency_mismatch` / `currency_conversion_unavailable`.
     """

    listing_id: str | Unset = UNSET
    channel: str | Unset = UNSET
    channel_listing_id: None | str | Unset = UNSET
    status: AvailabilityWriteResultSyncedChannelsItemStatus | Unset = UNSET
    error: None | str | Unset = UNSET
    auth_error: bool | Unset = UNSET
    skip_reason: AvailabilityWriteResultSyncedChannelsItemSkipReason | Unset = UNSET
    currency: str | Unset = UNSET
    source_currency: str | Unset = UNSET
    fx_rate: float | Unset = UNSET
    fx_rate_date: datetime.date | Unset = UNSET
    fx_markup_pct: float | Unset = UNSET
    price_refused: AvailabilityWriteResultSyncedChannelsItemPriceRefused | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.availability_write_result_synced_channels_item_price_refused import AvailabilityWriteResultSyncedChannelsItemPriceRefused
        listing_id = self.listing_id

        channel = self.channel

        channel_listing_id: None | str | Unset
        if isinstance(self.channel_listing_id, Unset):
            channel_listing_id = UNSET
        else:
            channel_listing_id = self.channel_listing_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        error: None | str | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        else:
            error = self.error

        auth_error = self.auth_error

        skip_reason: str | Unset = UNSET
        if not isinstance(self.skip_reason, Unset):
            skip_reason = self.skip_reason.value


        currency = self.currency

        source_currency = self.source_currency

        fx_rate = self.fx_rate

        fx_rate_date: str | Unset = UNSET
        if not isinstance(self.fx_rate_date, Unset):
            fx_rate_date = self.fx_rate_date.isoformat()

        fx_markup_pct = self.fx_markup_pct

        price_refused: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price_refused, Unset):
            price_refused = self.price_refused.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if channel is not UNSET:
            field_dict["channel"] = channel
        if channel_listing_id is not UNSET:
            field_dict["channelListingId"] = channel_listing_id
        if status is not UNSET:
            field_dict["status"] = status
        if error is not UNSET:
            field_dict["error"] = error
        if auth_error is not UNSET:
            field_dict["authError"] = auth_error
        if skip_reason is not UNSET:
            field_dict["skipReason"] = skip_reason
        if currency is not UNSET:
            field_dict["currency"] = currency
        if source_currency is not UNSET:
            field_dict["sourceCurrency"] = source_currency
        if fx_rate is not UNSET:
            field_dict["fxRate"] = fx_rate
        if fx_rate_date is not UNSET:
            field_dict["fxRateDate"] = fx_rate_date
        if fx_markup_pct is not UNSET:
            field_dict["fxMarkupPct"] = fx_markup_pct
        if price_refused is not UNSET:
            field_dict["priceRefused"] = price_refused

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.availability_write_result_synced_channels_item_price_refused import AvailabilityWriteResultSyncedChannelsItemPriceRefused
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        channel = d.pop("channel", UNSET)

        def _parse_channel_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_listing_id = _parse_channel_listing_id(d.pop("channelListingId", UNSET))


        _status = d.pop("status", UNSET)
        status: AvailabilityWriteResultSyncedChannelsItemStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = AvailabilityWriteResultSyncedChannelsItemStatus(_status)




        def _parse_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error = _parse_error(d.pop("error", UNSET))


        auth_error = d.pop("authError", UNSET)

        _skip_reason = d.pop("skipReason", UNSET)
        skip_reason: AvailabilityWriteResultSyncedChannelsItemSkipReason | Unset
        if isinstance(_skip_reason,  Unset):
            skip_reason = UNSET
        else:
            skip_reason = AvailabilityWriteResultSyncedChannelsItemSkipReason(_skip_reason)




        currency = d.pop("currency", UNSET)

        source_currency = d.pop("sourceCurrency", UNSET)

        fx_rate = d.pop("fxRate", UNSET)

        _fx_rate_date = d.pop("fxRateDate", UNSET)
        fx_rate_date: datetime.date | Unset
        if isinstance(_fx_rate_date,  Unset):
            fx_rate_date = UNSET
        else:
            fx_rate_date = isoparse(_fx_rate_date).date()




        fx_markup_pct = d.pop("fxMarkupPct", UNSET)

        _price_refused = d.pop("priceRefused", UNSET)
        price_refused: AvailabilityWriteResultSyncedChannelsItemPriceRefused | Unset
        if isinstance(_price_refused,  Unset):
            price_refused = UNSET
        else:
            price_refused = AvailabilityWriteResultSyncedChannelsItemPriceRefused.from_dict(_price_refused)




        availability_write_result_synced_channels_item = cls(
            listing_id=listing_id,
            channel=channel,
            channel_listing_id=channel_listing_id,
            status=status,
            error=error,
            auth_error=auth_error,
            skip_reason=skip_reason,
            currency=currency,
            source_currency=source_currency,
            fx_rate=fx_rate,
            fx_rate_date=fx_rate_date,
            fx_markup_pct=fx_markup_pct,
            price_refused=price_refused,
        )


        availability_write_result_synced_channels_item.additional_properties = d
        return availability_write_result_synced_channels_item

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
