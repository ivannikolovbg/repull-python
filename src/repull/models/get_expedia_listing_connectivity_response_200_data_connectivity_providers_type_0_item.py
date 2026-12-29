from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_0_item_services_item import GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0ItemServicesItem





T = TypeVar("T", bound="GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0Item")



@_attrs_define
class GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0Item:
    """ 
        Attributes:
            name (None | str | Unset):
            provider_id (None | str | Unset):
            availability_and_rates (bool | Unset):
            services (list[GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0ItemServicesItem] | Unset):
     """

    name: None | str | Unset = UNSET
    provider_id: None | str | Unset = UNSET
    availability_and_rates: bool | Unset = UNSET
    services: list[GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0ItemServicesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_0_item_services_item import GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0ItemServicesItem
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        provider_id: None | str | Unset
        if isinstance(self.provider_id, Unset):
            provider_id = UNSET
        else:
            provider_id = self.provider_id

        availability_and_rates = self.availability_and_rates

        services: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.services, Unset):
            services = []
            for services_item_data in self.services:
                services_item = services_item_data.to_dict()
                services.append(services_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if provider_id is not UNSET:
            field_dict["providerId"] = provider_id
        if availability_and_rates is not UNSET:
            field_dict["availabilityAndRates"] = availability_and_rates
        if services is not UNSET:
            field_dict["services"] = services

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_0_item_services_item import GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0ItemServicesItem
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_provider_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_id = _parse_provider_id(d.pop("providerId", UNSET))


        availability_and_rates = d.pop("availabilityAndRates", UNSET)

        _services = d.pop("services", UNSET)
        services: list[GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0ItemServicesItem] | Unset = UNSET
        if _services is not UNSET:
            services = []
            for services_item_data in _services:
                services_item = GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0ItemServicesItem.from_dict(services_item_data)



                services.append(services_item)


        get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_0_item = cls(
            name=name,
            provider_id=provider_id,
            availability_and_rates=availability_and_rates,
            services=services,
        )


        get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_0_item.additional_properties = d
        return get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_0_item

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
