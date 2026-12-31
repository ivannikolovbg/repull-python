from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_list_response_link_errors_item_channel import RatePlanListResponseLinkErrorsItemChannel
from ..models.rate_plan_list_response_link_errors_item_code import RatePlanListResponseLinkErrorsItemCode
from ..models.rate_plan_list_response_link_errors_item_kind import RatePlanListResponseLinkErrorsItemKind
from ..types import UNSET, Unset






T = TypeVar("T", bound="RatePlanListResponseLinkErrorsItem")



@_attrs_define
class RatePlanListResponseLinkErrorsItem:
    """ 
        Attributes:
            channel (RatePlanListResponseLinkErrorsItemChannel | Unset):
            room_type_id (str | Unset):
            kind (RatePlanListResponseLinkErrorsItemKind | Unset):
            code (RatePlanListResponseLinkErrorsItemCode | Unset): Partner Central does not offer linked plans on the
                property right now.
            error (str | Unset):
     """

    channel: RatePlanListResponseLinkErrorsItemChannel | Unset = UNSET
    room_type_id: str | Unset = UNSET
    kind: RatePlanListResponseLinkErrorsItemKind | Unset = UNSET
    code: RatePlanListResponseLinkErrorsItemCode | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        room_type_id = self.room_type_id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value


        code: str | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code.value


        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if room_type_id is not UNSET:
            field_dict["roomTypeId"] = room_type_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if code is not UNSET:
            field_dict["code"] = code
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: RatePlanListResponseLinkErrorsItemChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = RatePlanListResponseLinkErrorsItemChannel(_channel)




        room_type_id = d.pop("roomTypeId", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: RatePlanListResponseLinkErrorsItemKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = RatePlanListResponseLinkErrorsItemKind(_kind)




        _code = d.pop("code", UNSET)
        code: RatePlanListResponseLinkErrorsItemCode | Unset
        if isinstance(_code,  Unset):
            code = UNSET
        else:
            code = RatePlanListResponseLinkErrorsItemCode(_code)




        error = d.pop("error", UNSET)

        rate_plan_list_response_link_errors_item = cls(
            channel=channel,
            room_type_id=room_type_id,
            kind=kind,
            code=code,
            error=error,
        )


        rate_plan_list_response_link_errors_item.additional_properties = d
        return rate_plan_list_response_link_errors_item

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
