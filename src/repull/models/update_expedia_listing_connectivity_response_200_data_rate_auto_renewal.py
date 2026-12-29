from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateExpediaListingConnectivityResponse200DataRateAutoRenewal")



@_attrs_define
class UpdateExpediaListingConnectivityResponse200DataRateAutoRenewal:
    """ 
        Attributes:
            enabled (bool | None | Unset): Rate Auto-Renewal is on: Expedia extends the rates and availability forward by
                itself. `null`: Partner Central did not say.
            eligible (bool | None | Unset): Partner Central offers Rate Auto-Renewal for this property (it cannot be turned
                on otherwise).
            changed (bool | Unset): `false`: it was already at that value; nothing was sent.
     """

    enabled: bool | None | Unset = UNSET
    eligible: bool | None | Unset = UNSET
    changed: bool | Unset = UNSET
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

        changed = self.changed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if eligible is not UNSET:
            field_dict["eligible"] = eligible
        if changed is not UNSET:
            field_dict["changed"] = changed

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


        changed = d.pop("changed", UNSET)

        update_expedia_listing_connectivity_response_200_data_rate_auto_renewal = cls(
            enabled=enabled,
            eligible=eligible,
            changed=changed,
        )


        update_expedia_listing_connectivity_response_200_data_rate_auto_renewal.additional_properties = d
        return update_expedia_listing_connectivity_response_200_data_rate_auto_renewal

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
