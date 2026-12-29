from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_connectivity_response_200_data_rate_auto_renewal import UpdateExpediaListingConnectivityResponse200DataRateAutoRenewal





T = TypeVar("T", bound="UpdateExpediaListingConnectivityResponse200Data")



@_attrs_define
class UpdateExpediaListingConnectivityResponse200Data:
    """ 
        Attributes:
            property_id (str | Unset):
            rate_auto_renewal (UpdateExpediaListingConnectivityResponse200DataRateAutoRenewal | Unset):
     """

    property_id: str | Unset = UNSET
    rate_auto_renewal: UpdateExpediaListingConnectivityResponse200DataRateAutoRenewal | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_connectivity_response_200_data_rate_auto_renewal import UpdateExpediaListingConnectivityResponse200DataRateAutoRenewal
        property_id = self.property_id

        rate_auto_renewal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rate_auto_renewal, Unset):
            rate_auto_renewal = self.rate_auto_renewal.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if rate_auto_renewal is not UNSET:
            field_dict["rateAutoRenewal"] = rate_auto_renewal

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_connectivity_response_200_data_rate_auto_renewal import UpdateExpediaListingConnectivityResponse200DataRateAutoRenewal
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        _rate_auto_renewal = d.pop("rateAutoRenewal", UNSET)
        rate_auto_renewal: UpdateExpediaListingConnectivityResponse200DataRateAutoRenewal | Unset
        if isinstance(_rate_auto_renewal,  Unset):
            rate_auto_renewal = UNSET
        else:
            rate_auto_renewal = UpdateExpediaListingConnectivityResponse200DataRateAutoRenewal.from_dict(_rate_auto_renewal)




        update_expedia_listing_connectivity_response_200_data = cls(
            property_id=property_id,
            rate_auto_renewal=rate_auto_renewal,
        )


        update_expedia_listing_connectivity_response_200_data.additional_properties = d
        return update_expedia_listing_connectivity_response_200_data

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
