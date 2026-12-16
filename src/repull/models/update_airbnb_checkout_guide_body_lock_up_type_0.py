from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateAirbnbCheckoutGuideBodyLockUpType0")



@_attrs_define
class UpdateAirbnbCheckoutGuideBodyLockUpType0:
    """ 
        Attributes:
            enabled (bool):
            detail (None | str | Unset):
     """

    enabled: bool
    detail: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        detail: None | str | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        else:
            detail = self.detail


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "enabled": enabled,
        })
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        def _parse_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail = _parse_detail(d.pop("detail", UNSET))


        update_airbnb_checkout_guide_body_lock_up_type_0 = cls(
            enabled=enabled,
            detail=detail,
        )

        return update_airbnb_checkout_guide_body_lock_up_type_0

