from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_points_of_interest_response_200_data import UpdateExpediaListingPointsOfInterestResponse200Data
  from ..models.update_expedia_listing_points_of_interest_response_200_expedia import UpdateExpediaListingPointsOfInterestResponse200Expedia





T = TypeVar("T", bound="UpdateExpediaListingPointsOfInterestResponse200")



@_attrs_define
class UpdateExpediaListingPointsOfInterestResponse200:
    """ 
        Attributes:
            data (UpdateExpediaListingPointsOfInterestResponse200Data | Unset):
            expedia (UpdateExpediaListingPointsOfInterestResponse200Expedia | Unset): The Expedia property and room type the
                listing is a unit of.
            job_id (str | Unset): The Partner Central job that answered.
     """

    data: UpdateExpediaListingPointsOfInterestResponse200Data | Unset = UNSET
    expedia: UpdateExpediaListingPointsOfInterestResponse200Expedia | Unset = UNSET
    job_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_points_of_interest_response_200_data import UpdateExpediaListingPointsOfInterestResponse200Data
        from ..models.update_expedia_listing_points_of_interest_response_200_expedia import UpdateExpediaListingPointsOfInterestResponse200Expedia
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
        from ..models.update_expedia_listing_points_of_interest_response_200_data import UpdateExpediaListingPointsOfInterestResponse200Data
        from ..models.update_expedia_listing_points_of_interest_response_200_expedia import UpdateExpediaListingPointsOfInterestResponse200Expedia
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: UpdateExpediaListingPointsOfInterestResponse200Data | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = UpdateExpediaListingPointsOfInterestResponse200Data.from_dict(_data)




        _expedia = d.pop("expedia", UNSET)
        expedia: UpdateExpediaListingPointsOfInterestResponse200Expedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = UpdateExpediaListingPointsOfInterestResponse200Expedia.from_dict(_expedia)




        job_id = d.pop("jobId", UNSET)

        update_expedia_listing_points_of_interest_response_200 = cls(
            data=data,
            expedia=expedia,
            job_id=job_id,
        )


        update_expedia_listing_points_of_interest_response_200.additional_properties = d
        return update_expedia_listing_points_of_interest_response_200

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
