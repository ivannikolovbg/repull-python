from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="CreateExpediaAlterationBody")



@_attrs_define
class CreateExpediaAlterationBody:
    """ 
        Attributes:
            confirmation_code (str):
            check_in (datetime.date):
            check_out (datetime.date | Unset):
            reason (str | Unset):
            preview (bool | Unset):
     """

    confirmation_code: str
    check_in: datetime.date
    check_out: datetime.date | Unset = UNSET
    reason: str | Unset = UNSET
    preview: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        confirmation_code = self.confirmation_code

        check_in = self.check_in.isoformat()

        check_out: str | Unset = UNSET
        if not isinstance(self.check_out, Unset):
            check_out = self.check_out.isoformat()

        reason = self.reason

        preview = self.preview


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "confirmation_code": confirmation_code,
            "check_in": check_in,
        })
        if check_out is not UNSET:
            field_dict["check_out"] = check_out
        if reason is not UNSET:
            field_dict["reason"] = reason
        if preview is not UNSET:
            field_dict["preview"] = preview

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirmation_code = d.pop("confirmation_code")

        check_in = isoparse(d.pop("check_in")).date()




        _check_out = d.pop("check_out", UNSET)
        check_out: datetime.date | Unset
        if isinstance(_check_out,  Unset):
            check_out = UNSET
        else:
            check_out = isoparse(_check_out).date()




        reason = d.pop("reason", UNSET)

        preview = d.pop("preview", UNSET)

        create_expedia_alteration_body = cls(
            confirmation_code=confirmation_code,
            check_in=check_in,
            check_out=check_out,
            reason=reason,
            preview=preview,
        )


        create_expedia_alteration_body.additional_properties = d
        return create_expedia_alteration_body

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
