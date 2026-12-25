from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0_monthly_item import GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem





T = TypeVar("T", bound="GetListingQualityResponse200ChannelsAirbnbHostType0")



@_attrs_define
class GetListingQualityResponse200ChannelsAirbnbHostType0:
    """ Airbnb's quality statistics for the HOST ACCOUNT the listing is connected through (across all of that host's
    listings), month by month for up to the last 12 months, newest first. Returned with `type=stats` and `type=all`.
    `monthly` is empty until Repull's monthly sync has read the host; `host` is `null` when the listing's Airbnb
    connection has no host account.

        Attributes:
            airbnb_host_id (str): The Airbnb host (user) id. Example: 1234567890123456789.
            monthly (list[GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem]):
     """

    airbnb_host_id: str
    monthly: list[GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0_monthly_item import GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem
        airbnb_host_id = self.airbnb_host_id

        monthly = []
        for monthly_item_data in self.monthly:
            monthly_item = monthly_item_data.to_dict()
            monthly.append(monthly_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "airbnbHostId": airbnb_host_id,
            "monthly": monthly,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_listing_quality_response_200_channels_airbnb_host_type_0_monthly_item import GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem
        d = dict(src_dict)
        airbnb_host_id = d.pop("airbnbHostId")

        monthly = []
        _monthly = d.pop("monthly")
        for monthly_item_data in (_monthly):
            monthly_item = GetListingQualityResponse200ChannelsAirbnbHostType0MonthlyItem.from_dict(monthly_item_data)



            monthly.append(monthly_item)


        get_listing_quality_response_200_channels_airbnb_host_type_0 = cls(
            airbnb_host_id=airbnb_host_id,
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
