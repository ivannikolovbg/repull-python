from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.delete_airbnb_listing_contract_response_200_data import DeleteAirbnbListingContractResponse200Data





T = TypeVar("T", bound="DeleteAirbnbListingContractResponse200")



@_attrs_define
class DeleteAirbnbListingContractResponse200:
    """ 
        Attributes:
            data (DeleteAirbnbListingContractResponse200Data):
     """

    data: DeleteAirbnbListingContractResponse200Data
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.delete_airbnb_listing_contract_response_200_data import DeleteAirbnbListingContractResponse200Data
        data = self.data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "data": data,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delete_airbnb_listing_contract_response_200_data import DeleteAirbnbListingContractResponse200Data
        d = dict(src_dict)
        data = DeleteAirbnbListingContractResponse200Data.from_dict(d.pop("data"))




        delete_airbnb_listing_contract_response_200 = cls(
            data=data,
        )


        delete_airbnb_listing_contract_response_200.additional_properties = d
        return delete_airbnb_listing_contract_response_200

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
