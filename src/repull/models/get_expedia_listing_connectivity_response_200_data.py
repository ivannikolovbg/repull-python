from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_expedia_listing_connectivity_response_200_data_connectivity import GetExpediaListingConnectivityResponse200DataConnectivity





T = TypeVar("T", bound="GetExpediaListingConnectivityResponse200Data")



@_attrs_define
class GetExpediaListingConnectivityResponse200Data:
    """ 
        Attributes:
            property_id (str | Unset):
            connectivity (GetExpediaListingConnectivityResponse200DataConnectivity | Unset):
     """

    property_id: str | Unset = UNSET
    connectivity: GetExpediaListingConnectivityResponse200DataConnectivity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity import GetExpediaListingConnectivityResponse200DataConnectivity
        property_id = self.property_id

        connectivity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connectivity, Unset):
            connectivity = self.connectivity.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if connectivity is not UNSET:
            field_dict["connectivity"] = connectivity

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity import GetExpediaListingConnectivityResponse200DataConnectivity
        d = dict(src_dict)
        property_id = d.pop("propertyId", UNSET)

        _connectivity = d.pop("connectivity", UNSET)
        connectivity: GetExpediaListingConnectivityResponse200DataConnectivity | Unset
        if isinstance(_connectivity,  Unset):
            connectivity = UNSET
        else:
            connectivity = GetExpediaListingConnectivityResponse200DataConnectivity.from_dict(_connectivity)




        get_expedia_listing_connectivity_response_200_data = cls(
            property_id=property_id,
            connectivity=connectivity,
        )


        get_expedia_listing_connectivity_response_200_data.additional_properties = d
        return get_expedia_listing_connectivity_response_200_data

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
