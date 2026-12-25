from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0_source import GetListingQualityResponse200ChannelsAirbnbHostType0Source
from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0_monthly_item import GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsAirbnbHostType0")



@_attrs_define
class GetListingQualityResponse200ChannelsAirbnbHostType0:
    """ Quality statistics for the Airbnb HOST ACCOUNT the listing is connected through, month by month, newest first.
    Returned with `type=stats` and `type=all`. `source` says where the months come from: `airbnb` = Airbnb's own numbers
    for the host account (used whenever Repull has them); `listings_aggregate` = summed by Repull from the stats of that
    host's listings in your workspace that your API key can read (inactive listings and listings in other workspaces are
    left out). Airbnb's quality statistics API currently returns listing rows only, so `listings_aggregate` is what you
    get today: the two counts are summed, the two rates are `null`, and `listingsCovered` gives the basis of each month.
    `monthly` is empty when no month is stored yet; `host` is `null` when the listing's Airbnb connection has no host
    account.

        Attributes:
            airbnb_host_id (str): The Airbnb host (user) id. Example: 1234567890123456789.
            source (GetListingQualityResponse200ChannelsAirbnbHostType0Source): `airbnb`: Airbnb's own host-account numbers.
                `listings_aggregate`: summed by Repull from the host's listings in your workspace (counts summed, rates `null`).
                Example: listings_aggregate.
            monthly (list[GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem]):
     """

    airbnb_host_id: str
    source: GetListingQualityResponse200ChannelsAirbnbHostType0Source
    monthly: list[GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0_monthly_item import GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem
        airbnb_host_id = self.airbnb_host_id

        source = self.source.value

        monthly = []
        for monthly_item_data in self.monthly:
            monthly_item = monthly_item_data.to_dict()
            monthly.append(monthly_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "airbnbHostId": airbnb_host_id,
            "source": source,
            "monthly": monthly,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0_monthly_item import GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem
        d = dict(src_dict)
        airbnb_host_id = d.pop("airbnbHostId")

        source = GetListingQualityResponse200ChannelsAirbnbHostType0Source(d.pop("source"))




        monthly = []
        _monthly = d.pop("monthly")
        for monthly_item_data in (_monthly):
            monthly_item = GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem.from_dict(monthly_item_data)



            monthly.append(monthly_item)


        get_listing_quality_response_200_channels_airbnb_host_type_0 = cls(
            airbnb_host_id=airbnb_host_id,
            source=source,
            monthly=monthly,
        )


        get_listing_quality_response_200_channels_airbnb_host_type_0.additional_properties = d
        return get_listing_quality_response_200_channels_airbnb_host_type_0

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
