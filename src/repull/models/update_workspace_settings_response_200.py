from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.update_workspace_settings_response_200_card_vault import UpdateWorkspaceSettingsResponse200CardVault





T = TypeVar("T", bound="UpdateWorkspaceSettingsResponse200")



@_attrs_define
class UpdateWorkspaceSettingsResponse200:
    """ 
        Attributes:
            card_vault (UpdateWorkspaceSettingsResponse200CardVault):
     """

    card_vault: UpdateWorkspaceSettingsResponse200CardVault
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_workspace_settings_response_200_card_vault import UpdateWorkspaceSettingsResponse200CardVault
        card_vault = self.card_vault.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "cardVault": card_vault,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_workspace_settings_response_200_card_vault import UpdateWorkspaceSettingsResponse200CardVault
        d = dict(src_dict)
        card_vault = UpdateWorkspaceSettingsResponse200CardVault.from_dict(d.pop("cardVault"))




        update_workspace_settings_response_200 = cls(
            card_vault=card_vault,
        )


        update_workspace_settings_response_200.additional_properties = d
        return update_workspace_settings_response_200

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
