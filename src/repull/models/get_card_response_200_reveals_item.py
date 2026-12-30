from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_card_response_200_reveals_item_kind import GetCardResponse200RevealsItemKind
from ..models.get_card_response_200_reveals_item_scopes_item import GetCardResponse200RevealsItemScopesItem
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="GetCardResponse200RevealsItem")



@_attrs_define
class GetCardResponse200RevealsItem:
    """ 
        Attributes:
            created_at (datetime.datetime): When the link (or PCI session) was created.
            created_by (None | str): Who asked for it: `apiKey:<id>`, `user:<id>` (dashboard) or `pci_session`. Example:
                apiKey:412.
            kind (GetCardResponse200RevealsItemKind):
            scopes (list[GetCardResponse200RevealsItemScopesItem]):
            opened_at (datetime.datetime | None): When the link was used; `null` if never opened.
            opened_by_ip (None | str): The IP address that opened it.
            cvc_shown (bool): Whether this view showed the security code (shown once per card).
     """

    created_at: datetime.datetime
    created_by: None | str
    kind: GetCardResponse200RevealsItemKind
    scopes: list[GetCardResponse200RevealsItemScopesItem]
    opened_at: datetime.datetime | None
    opened_by_ip: None | str
    cvc_shown: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        created_by: None | str
        created_by = self.created_by

        kind = self.kind.value

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item = scopes_item_data.value
            scopes.append(scopes_item)



        opened_at: None | str
        if isinstance(self.opened_at, datetime.datetime):
            opened_at = self.opened_at.isoformat()
        else:
            opened_at = self.opened_at

        opened_by_ip: None | str
        opened_by_ip = self.opened_by_ip

        cvc_shown = self.cvc_shown


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "createdAt": created_at,
            "createdBy": created_by,
            "kind": kind,
            "scopes": scopes,
            "openedAt": opened_at,
            "openedByIp": opened_by_ip,
            "cvcShown": cvc_shown,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = isoparse(d.pop("createdAt"))




        def _parse_created_by(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        created_by = _parse_created_by(d.pop("createdBy"))


        kind = GetCardResponse200RevealsItemKind(d.pop("kind"))




        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in (_scopes):
            scopes_item = GetCardResponse200RevealsItemScopesItem(scopes_item_data)



            scopes.append(scopes_item)


        def _parse_opened_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                opened_at_type_0 = isoparse(data)



                return opened_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        opened_at = _parse_opened_at(d.pop("openedAt"))


        def _parse_opened_by_ip(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        opened_by_ip = _parse_opened_by_ip(d.pop("openedByIp"))


        cvc_shown = d.pop("cvcShown")

        get_card_response_200_reveals_item = cls(
            created_at=created_at,
            created_by=created_by,
            kind=kind,
            scopes=scopes,
            opened_at=opened_at,
            opened_by_ip=opened_by_ip,
            cvc_shown=cvc_shown,
        )


        get_card_response_200_reveals_item.additional_properties = d
        return get_card_response_200_reveals_item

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
