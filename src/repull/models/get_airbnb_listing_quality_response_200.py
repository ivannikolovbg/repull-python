from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_data_freshness import AirbnbDataFreshness
  from ..models.get_airbnb_listing_quality_response_200_host_type_0 import GetAirbnbListingQualityResponse200HostType0
  from ..models.import_notice import ImportNotice





T = TypeVar("T", bound="GetAirbnbListingQualityResponse200")



@_attrs_define
class GetAirbnbListingQualityResponse200:
    """ 
        Attributes:
            data (Any): Shape depends on `type`: an object `{ standards, issues }` for `all`/`standards`, or an array for
                `issues`/`stats`.
            data_freshness (AirbnbDataFreshness): Top-level freshness indicator for any DB-backed Airbnb read. Tells
                consumers WHY a column may be `null` or stale without sprinkling per-row error envelopes through the response.
                The endpoint always returns 200 + DB data; this field is the single signal for "should I prompt the user to
                reconnect / wait for sync?".

                A workspace can connect several Airbnb accounts, so the answer has two levels. `accounts[]` carries the verdict
                per account; the top-level fields aggregate it. Scope a request with `?account_id=` and `accounts[]` holds
                exactly that account, with the top-level fields mirroring it.
            host (GetAirbnbListingQualityResponse200HostType0 | None | Unset): Quality statistics for the Airbnb HOST
                ACCOUNT the listing is connected through, month by month, newest first. Returned with `type=stats` and
                `type=all`. `source` says where the months come from: `airbnb` = Airbnb's own numbers for the host account (used
                whenever Repull has them); `listings_aggregate` = summed by Repull from the stats of that host's listings in
                your workspace that your API key can read (inactive listings and listings in other workspaces are left out).
                Airbnb's quality statistics API currently returns listing rows only, so `listings_aggregate` is what you get
                today: the two counts are summed, the two rates are `null`, and `listingsCovered` gives the basis of each month.
                `monthly` is empty when no month is stored yet; `host` is `null` when the listing's Airbnb connection has no
                host account.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    data: Any
    data_freshness: AirbnbDataFreshness
    host: GetAirbnbListingQualityResponse200HostType0 | None | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.get_airbnb_listing_quality_response_200_host_type_0 import GetAirbnbListingQualityResponse200HostType0
        from ..models.import_notice import ImportNotice
        data = self.data

        data_freshness = self.data_freshness.to_dict()

        host: dict[str, Any] | None | Unset
        if isinstance(self.host, Unset):
            host = UNSET
        elif isinstance(self.host, GetAirbnbListingQualityResponse200HostType0):
            host = self.host.to_dict()
        else:
            host = self.host

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
            "dataFreshness": data_freshness,
        })
        if host is not UNSET:
            field_dict["host"] = host
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_data_freshness import AirbnbDataFreshness
        from ..models.get_airbnb_listing_quality_response_200_host_type_0 import GetAirbnbListingQualityResponse200HostType0
        from ..models.import_notice import ImportNotice
        d = dict(src_dict)
        data = d.pop("data")

        data_freshness = AirbnbDataFreshness.from_dict(d.pop("dataFreshness"))




        def _parse_host(data: object) -> GetAirbnbListingQualityResponse200HostType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                host_type_0 = GetAirbnbListingQualityResponse200HostType0.from_dict(data)



                return host_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetAirbnbListingQualityResponse200HostType0 | None | Unset, data)

        host = _parse_host(d.pop("host", UNSET))


        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_airbnb_listing_quality_response_200 = cls(
            data=data,
            data_freshness=data_freshness,
            host=host,
            import_notice=import_notice,
        )


        get_airbnb_listing_quality_response_200.additional_properties = d
        return get_airbnb_listing_quality_response_200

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
