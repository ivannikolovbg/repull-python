from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateWorkspaceSettingsBodyCardVault")



@_attrs_define
class UpdateWorkspaceSettingsBodyCardVault:
    """ 
        Attributes:
            enabled (bool | Unset):
            delete_after_days (int | None | Unset):
     """

    enabled: bool | Unset = UNSET
    delete_after_days: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        delete_after_days: int | None | Unset
        if isinstance(self.delete_after_days, Unset):
            delete_after_days = UNSET
        else:
            delete_after_days = self.delete_after_days


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if delete_after_days is not UNSET:
            field_dict["deleteAfterDays"] = delete_after_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        def _parse_delete_after_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        delete_after_days = _parse_delete_after_days(d.pop("deleteAfterDays", UNSET))


        update_workspace_settings_body_card_vault = cls(
            enabled=enabled,
            delete_after_days=delete_after_days,
        )


        update_workspace_settings_body_card_vault.additional_properties = d
        return update_workspace_settings_body_card_vault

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
