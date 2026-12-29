from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_1 import GetExpediaListingConnectivityResponse200DataConnectivityProvidersType1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_auto_rate_match_type_0 import GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType0
  from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_auto_rate_match_type_1 import GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType1
  from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_errors_type_0_item import GetExpediaListingConnectivityResponse200DataConnectivityErrorsType0Item
  from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_0_item import GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0Item
  from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_rate_auto_renewal_type_0 import GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0
  from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_rate_auto_renewal_type_1 import GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType1





T = TypeVar("T", bound="GetExpediaListingConnectivityResponse200DataConnectivity")



@_attrs_define
class GetExpediaListingConnectivityResponse200DataConnectivity:
    """ 
        Attributes:
            connected (bool | None | Unset): Partner Central's own "connected property" flag; `null` = can't tell.
            providers (GetExpediaListingConnectivityResponse200DataConnectivityProvidersType1 |
                list[GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0Item] | Unset): The connected channel
                managers / connectivity providers, or `unknown` when Partner Central lists none (never read as "no channel
                manager").
            can_add_provider (bool | None | Unset):
            auto_rate_match (GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType0 |
                GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType1 | Unset):
            rate_auto_renewal (GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0 |
                GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType1 | None | Unset):
            errors (list[GetExpediaListingConnectivityResponse200DataConnectivityErrorsType0Item] | None | Unset):
     """

    connected: bool | None | Unset = UNSET
    providers: GetExpediaListingConnectivityResponse200DataConnectivityProvidersType1 | list[GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0Item] | Unset = UNSET
    can_add_provider: bool | None | Unset = UNSET
    auto_rate_match: GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType0 | GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType1 | Unset = UNSET
    rate_auto_renewal: GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0 | GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType1 | None | Unset = UNSET
    errors: list[GetExpediaListingConnectivityResponse200DataConnectivityErrorsType0Item] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_auto_rate_match_type_0 import GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType0
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_auto_rate_match_type_1 import GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType1
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_errors_type_0_item import GetExpediaListingConnectivityResponse200DataConnectivityErrorsType0Item
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_0_item import GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0Item
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_rate_auto_renewal_type_0 import GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_rate_auto_renewal_type_1 import GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType1
        connected: bool | None | Unset
        if isinstance(self.connected, Unset):
            connected = UNSET
        else:
            connected = self.connected

        providers: list[dict[str, Any]] | str | Unset
        if isinstance(self.providers, Unset):
            providers = UNSET
        elif isinstance(self.providers, list):
            providers = []
            for providers_type_0_item_data in self.providers:
                providers_type_0_item = providers_type_0_item_data.to_dict()
                providers.append(providers_type_0_item)


        else:
            providers = self.providers.value


        can_add_provider: bool | None | Unset
        if isinstance(self.can_add_provider, Unset):
            can_add_provider = UNSET
        else:
            can_add_provider = self.can_add_provider

        auto_rate_match: dict[str, Any] | Unset
        if isinstance(self.auto_rate_match, Unset):
            auto_rate_match = UNSET
        elif isinstance(self.auto_rate_match, GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType0):
            auto_rate_match = self.auto_rate_match.to_dict()
        else:
            auto_rate_match = self.auto_rate_match.to_dict()


        rate_auto_renewal: dict[str, Any] | None | Unset
        if isinstance(self.rate_auto_renewal, Unset):
            rate_auto_renewal = UNSET
        elif isinstance(self.rate_auto_renewal, GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0):
            rate_auto_renewal = self.rate_auto_renewal.to_dict()
        elif isinstance(self.rate_auto_renewal, GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType1):
            rate_auto_renewal = self.rate_auto_renewal.to_dict()
        else:
            rate_auto_renewal = self.rate_auto_renewal

        errors: list[dict[str, Any]] | None | Unset
        if isinstance(self.errors, Unset):
            errors = UNSET
        elif isinstance(self.errors, list):
            errors = []
            for errors_type_0_item_data in self.errors:
                errors_type_0_item = errors_type_0_item_data.to_dict()
                errors.append(errors_type_0_item)


        else:
            errors = self.errors


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if connected is not UNSET:
            field_dict["connected"] = connected
        if providers is not UNSET:
            field_dict["providers"] = providers
        if can_add_provider is not UNSET:
            field_dict["canAddProvider"] = can_add_provider
        if auto_rate_match is not UNSET:
            field_dict["autoRateMatch"] = auto_rate_match
        if rate_auto_renewal is not UNSET:
            field_dict["rateAutoRenewal"] = rate_auto_renewal
        if errors is not UNSET:
            field_dict["errors"] = errors

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_auto_rate_match_type_0 import GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType0
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_auto_rate_match_type_1 import GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType1
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_errors_type_0_item import GetExpediaListingConnectivityResponse200DataConnectivityErrorsType0Item
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_providers_type_0_item import GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0Item
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_rate_auto_renewal_type_0 import GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0
        from ..models.get_expedia_listing_connectivity_response_200_data_connectivity_rate_auto_renewal_type_1 import GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType1
        d = dict(src_dict)
        def _parse_connected(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        connected = _parse_connected(d.pop("connected", UNSET))


        def _parse_providers(data: object) -> GetExpediaListingConnectivityResponse200DataConnectivityProvidersType1 | list[GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0Item] | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                providers_type_0 = []
                _providers_type_0 = data
                for providers_type_0_item_data in (_providers_type_0):
                    providers_type_0_item = GetExpediaListingConnectivityResponse200DataConnectivityProvidersType0Item.from_dict(providers_type_0_item_data)



                    providers_type_0.append(providers_type_0_item)

                return providers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, str):
                raise TypeError()
            providers_type_1 = GetExpediaListingConnectivityResponse200DataConnectivityProvidersType1(data)



            return providers_type_1

        providers = _parse_providers(d.pop("providers", UNSET))


        def _parse_can_add_provider(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        can_add_provider = _parse_can_add_provider(d.pop("canAddProvider", UNSET))


        def _parse_auto_rate_match(data: object) -> GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType0 | GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType1 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                auto_rate_match_type_0 = GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType0.from_dict(data)



                return auto_rate_match_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            auto_rate_match_type_1 = GetExpediaListingConnectivityResponse200DataConnectivityAutoRateMatchType1.from_dict(data)



            return auto_rate_match_type_1

        auto_rate_match = _parse_auto_rate_match(d.pop("autoRateMatch", UNSET))


        def _parse_rate_auto_renewal(data: object) -> GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0 | GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rate_auto_renewal_type_0 = GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0.from_dict(data)



                return rate_auto_renewal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rate_auto_renewal_type_1 = GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType1.from_dict(data)



                return rate_auto_renewal_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0 | GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType1 | None | Unset, data)

        rate_auto_renewal = _parse_rate_auto_renewal(d.pop("rateAutoRenewal", UNSET))


        def _parse_errors(data: object) -> list[GetExpediaListingConnectivityResponse200DataConnectivityErrorsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                errors_type_0 = []
                _errors_type_0 = data
                for errors_type_0_item_data in (_errors_type_0):
                    errors_type_0_item = GetExpediaListingConnectivityResponse200DataConnectivityErrorsType0Item.from_dict(errors_type_0_item_data)



                    errors_type_0.append(errors_type_0_item)

                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetExpediaListingConnectivityResponse200DataConnectivityErrorsType0Item] | None | Unset, data)

        errors = _parse_errors(d.pop("errors", UNSET))


        get_expedia_listing_connectivity_response_200_data_connectivity = cls(
            connected=connected,
            providers=providers,
            can_add_provider=can_add_provider,
            auto_rate_match=auto_rate_match,
            rate_auto_renewal=rate_auto_renewal,
            errors=errors,
        )


        get_expedia_listing_connectivity_response_200_data_connectivity.additional_properties = d
        return get_expedia_listing_connectivity_response_200_data_connectivity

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
