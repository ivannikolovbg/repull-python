from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CreateExpediaListingCancellationPolicyBody")



@_attrs_define
class CreateExpediaListingCancellationPolicyBody:
    """ 
        Attributes:
            name (str):
            window (int | str):
            penalty (str | Unset):
            rate_plan_ids (list[str] | Unset):
     """

    name: str
    window: int | str
    penalty: str | Unset = UNSET
    rate_plan_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        window: int | str
        window = self.window

        penalty = self.penalty

        rate_plan_ids: list[str] | Unset = UNSET
        if not isinstance(self.rate_plan_ids, Unset):
            rate_plan_ids = self.rate_plan_ids




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "window": window,
        })
        if penalty is not UNSET:
            field_dict["penalty"] = penalty
        if rate_plan_ids is not UNSET:
            field_dict["ratePlanIds"] = rate_plan_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_window(data: object) -> int | str:
            return cast(int | str, data)

        window = _parse_window(d.pop("window"))


        penalty = d.pop("penalty", UNSET)

        rate_plan_ids = cast(list[str], d.pop("ratePlanIds", UNSET))


        create_expedia_listing_cancellation_policy_body = cls(
            name=name,
            window=window,
            penalty=penalty,
            rate_plan_ids=rate_plan_ids,
        )


        create_expedia_listing_cancellation_policy_body.additional_properties = d
        return create_expedia_listing_cancellation_policy_body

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
