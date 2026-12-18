from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PublishListingToVrboResponse202JobFollowUpType0")



@_attrs_define
class PublishListingToVrboResponse202JobFollowUpType0:
    """ Creation, once `linked`: the push that writes what the creation itself does not — the listing's `vrbo` fields (Vrbo
    amenity values, Additional info, story, custom rules, welcome guide), living rooms with beds and room descriptions.
    Poll it with its `jobId`; `null` `jobId` with no `error` means there was nothing more to write. When it could not
    start (`error`, e.g. Vrbo paused the account), the next read of the creation starts it.

        Attributes:
            job_id (None | str | Unset):  Example: vrbo_push_33_1797553937593.
            sections (list[str] | Unset):  Example: ['amenities', 'additional-info', 'rooms', 'story'].
            error (str | Unset):
     """

    job_id: None | str | Unset = UNSET
    sections: list[str] | Unset = UNSET
    error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        else:
            job_id = self.job_id

        sections: list[str] | Unset = UNSET
        if not isinstance(self.sections, Unset):
            sections = self.sections



        error = self.error


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if sections is not UNSET:
            field_dict["sections"] = sections
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_job_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_id = _parse_job_id(d.pop("jobId", UNSET))


        sections = cast(list[str], d.pop("sections", UNSET))


        error = d.pop("error", UNSET)

        publish_listing_to_vrbo_response_202_job_follow_up_type_0 = cls(
            job_id=job_id,
            sections=sections,
            error=error,
        )


        publish_listing_to_vrbo_response_202_job_follow_up_type_0.additional_properties = d
        return publish_listing_to_vrbo_response_202_job_follow_up_type_0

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
