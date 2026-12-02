from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="UpdateExpediaListingCancellationPolicyBody")



@_attrs_define
class UpdateExpediaListingCancellationPolicyBody:
    """ 
        Attributes:
            window (int | str):
            policy_id (str | Unset):
            name (str | Unset):
            penalty (str | Unset):
     """

    window: int | str
    policy_id: str | Unset = UNSET
    name: str | Unset = UNSET
    penalty: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        window: int | str
        window = self.window

        policy_id = self.policy_id

        name = self.name

        penalty = self.penalty


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "window": window,
        })
        if policy_id is not UNSET:
            field_dict["policyId"] = policy_id
        if name is not UNSET:
            field_dict["name"] = name
        if penalty is not UNSET:
            field_dict["penalty"] = penalty

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_window(data: object) -> int | str:
            return cast(int | str, data)

        window = _parse_window(d.pop("window"))


        policy_id = d.pop("policyId", UNSET)

        name = d.pop("name", UNSET)

        penalty = d.pop("penalty", UNSET)

        update_expedia_listing_cancellation_policy_body = cls(
            window=window,
            policy_id=policy_id,
            name=name,
            penalty=penalty,
        )


        update_expedia_listing_cancellation_policy_body.additional_properties = d
        return update_expedia_listing_cancellation_policy_body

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
