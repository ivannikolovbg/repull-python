from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_expedia_listing_cancellation_policy_response_201_data import CreateExpediaListingCancellationPolicyResponse201Data
  from ..models.create_expedia_listing_cancellation_policy_response_201_expedia import CreateExpediaListingCancellationPolicyResponse201Expedia





T = TypeVar("T", bound="CreateExpediaListingCancellationPolicyResponse201")



@_attrs_define
class CreateExpediaListingCancellationPolicyResponse201:
    """ 
        Attributes:
            data (CreateExpediaListingCancellationPolicyResponse201Data | Unset):
            expedia (CreateExpediaListingCancellationPolicyResponse201Expedia | Unset): The Expedia property and room type
                the listing is a unit of.
            job_id (str | Unset): The Partner Central job that answered.
     """

    data: CreateExpediaListingCancellationPolicyResponse201Data | Unset = UNSET
    expedia: CreateExpediaListingCancellationPolicyResponse201Expedia | Unset = UNSET
    job_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_expedia_listing_cancellation_policy_response_201_data import CreateExpediaListingCancellationPolicyResponse201Data
        from ..models.create_expedia_listing_cancellation_policy_response_201_expedia import CreateExpediaListingCancellationPolicyResponse201Expedia
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()

        job_id = self.job_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if expedia is not UNSET:
            field_dict["expedia"] = expedia
        if job_id is not UNSET:
            field_dict["jobId"] = job_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_expedia_listing_cancellation_policy_response_201_data import CreateExpediaListingCancellationPolicyResponse201Data
        from ..models.create_expedia_listing_cancellation_policy_response_201_expedia import CreateExpediaListingCancellationPolicyResponse201Expedia
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: CreateExpediaListingCancellationPolicyResponse201Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = CreateExpediaListingCancellationPolicyResponse201Data.from_dict(_data)




        _expedia = d.pop("expedia", UNSET)
        expedia: CreateExpediaListingCancellationPolicyResponse201Expedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = CreateExpediaListingCancellationPolicyResponse201Expedia.from_dict(_expedia)




        job_id = d.pop("jobId", UNSET)

        create_expedia_listing_cancellation_policy_response_201 = cls(
            data=data,
            expedia=expedia,
            job_id=job_id,
        )


        create_expedia_listing_cancellation_policy_response_201.additional_properties = d
        return create_expedia_listing_cancellation_policy_response_201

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
