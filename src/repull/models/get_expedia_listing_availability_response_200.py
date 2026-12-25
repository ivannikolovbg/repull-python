from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_expedia_listing_availability_response_200_coverage import GetExpediaListingAvailabilityResponse200Coverage
  from ..models.get_expedia_listing_availability_response_200_days_item import GetExpediaListingAvailabilityResponse200DaysItem
  from ..models.get_expedia_listing_availability_response_200_expedia import GetExpediaListingAvailabilityResponse200Expedia
  from ..models.get_expedia_listing_availability_response_200_range import GetExpediaListingAvailabilityResponse200Range
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetExpediaListingAvailabilityResponse200")



@_attrs_define
class GetExpediaListingAvailabilityResponse200:
    """ 
        Attributes:
            listing_id (str | Unset):
            channel (str | Unset):
            expedia (GetExpediaListingAvailabilityResponse200Expedia | Unset): The Expedia room type this listing is a unit
                of.
            currency (None | str | Unset):
            range_ (GetExpediaListingAvailabilityResponse200Range | Unset):
            days (list[GetExpediaListingAvailabilityResponse200DaysItem] | Unset):
            coverage (GetExpediaListingAvailabilityResponse200Coverage | Unset):
            warning (str | Unset):
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    listing_id: str | Unset = UNSET
    channel: str | Unset = UNSET
    expedia: GetExpediaListingAvailabilityResponse200Expedia | Unset = UNSET
    currency: None | str | Unset = UNSET
    range_: GetExpediaListingAvailabilityResponse200Range | Unset = UNSET
    days: list[GetExpediaListingAvailabilityResponse200DaysItem] | Unset = UNSET
    coverage: GetExpediaListingAvailabilityResponse200Coverage | Unset = UNSET
    warning: str | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_expedia_listing_availability_response_200_coverage import GetExpediaListingAvailabilityResponse200Coverage
        from ..models.get_expedia_listing_availability_response_200_days_item import GetExpediaListingAvailabilityResponse200DaysItem
        from ..models.get_expedia_listing_availability_response_200_expedia import GetExpediaListingAvailabilityResponse200Expedia
        from ..models.get_expedia_listing_availability_response_200_range import GetExpediaListingAvailabilityResponse200Range
        from ..models.import_notice import ImportNotice
        listing_id = self.listing_id

        channel = self.channel

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        range_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.range_, Unset):
            range_ = self.range_.to_dict()

        days: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.days, Unset):
            days = []
            for days_item_data in self.days:
                days_item = days_item_data.to_dict()
                days.append(days_item)



        coverage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.coverage, Unset):
            coverage = self.coverage.to_dict()

        warning = self.warning

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if channel is not UNSET:
            field_dict["channel"] = channel
        if expedia is not UNSET:
            field_dict["expedia"] = expedia
        if currency is not UNSET:
            field_dict["currency"] = currency
        if range_ is not UNSET:
            field_dict["range"] = range_
        if days is not UNSET:
            field_dict["days"] = days
        if coverage is not UNSET:
            field_dict["coverage"] = coverage
        if warning is not UNSET:
            field_dict["warning"] = warning
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_expedia_listing_availability_response_200_coverage import GetExpediaListingAvailabilityResponse200Coverage
        from ..models.get_expedia_listing_availability_response_200_days_item import GetExpediaListingAvailabilityResponse200DaysItem
        from ..models.get_expedia_listing_availability_response_200_expedia import GetExpediaListingAvailabilityResponse200Expedia
        from ..models.get_expedia_listing_availability_response_200_range import GetExpediaListingAvailabilityResponse200Range
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        listing_id = d.pop("listingId", UNSET)

        channel = d.pop("channel", UNSET)

        _expedia = d.pop("expedia", UNSET)
        expedia: GetExpediaListingAvailabilityResponse200Expedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = GetExpediaListingAvailabilityResponse200Expedia.from_dict(_expedia)




        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))


        _range_ = d.pop("range", UNSET)
        range_: GetExpediaListingAvailabilityResponse200Range | Unset
        if isinstance(_range_,  Unset):
            range_ = UNSET
        else:
            range_ = GetExpediaListingAvailabilityResponse200Range.from_dict(_range_)




        _days = d.pop("days", UNSET)
        days: list[GetExpediaListingAvailabilityResponse200DaysItem] | Unset = UNSET
        if _days is not UNSET:
            days = []
            for days_item_data in _days:
                days_item = GetExpediaListingAvailabilityResponse200DaysItem.from_dict(days_item_data)



                days.append(days_item)


        _coverage = d.pop("coverage", UNSET)
        coverage: GetExpediaListingAvailabilityResponse200Coverage | Unset
        if isinstance(_coverage,  Unset):
            coverage = UNSET
        else:
            coverage = GetExpediaListingAvailabilityResponse200Coverage.from_dict(_coverage)




        warning = d.pop("warning", UNSET)

        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_expedia_listing_availability_response_200 = cls(
            listing_id=listing_id,
            channel=channel,
            expedia=expedia,
            currency=currency,
            range_=range_,
            days=days,
            coverage=coverage,
            warning=warning,
            import_notice=import_notice,
        )


        get_expedia_listing_availability_response_200.additional_properties = d
        return get_expedia_listing_availability_response_200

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
