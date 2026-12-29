from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0")



@_attrs_define
class GetExpediaListingConnectivityResponse200DataConnectivityRateAutoRenewalType0:
    """ 
        Attributes:
            enabled (bool | None | Unset): Rate Auto-Renewal is on: Expedia extends the rates and availability forward by
                itself. `null`: Partner Central did not say.
            eligible (bool | None | Unset): Partner Central offers Rate Auto-Renewal for this property (it cannot be turned
                on otherwise).
     """

    enabled: bool | None | Unset = UNSET
    eligible: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        eligible: bool | None | Unset
        if isinstance(self.eligible, Unset):
            eligible = UNSET
        else:
            eligible = self.eligible


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if eligible is not UNSET:
            field_dict["eligible"] = eligible

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enabled = _parse_enabled(d.pop("enabled", UNSET))


        def _parse_eligible(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        eligible = _parse_eligible(d.pop("eligible", UNSET))


        get_expedia_listing_connectivity_response_200_data_connectivity_rate_auto_renewal_type_0 = cls(
            enabled=enabled,
            eligible=eligible,
        )


        get_expedia_listing_connectivity_response_200_data_connectivity_rate_auto_renewal_type_0.additional_properties = d
        return get_expedia_listing_connectivity_response_200_data_connectivity_rate_auto_renewal_type_0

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
