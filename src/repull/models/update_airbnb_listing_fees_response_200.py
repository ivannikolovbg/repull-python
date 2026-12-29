from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_listing_fees_response_200_fees_item import UpdateAirbnbListingFeesResponse200FeesItem





T = TypeVar("T", bound="UpdateAirbnbListingFeesResponse200")



@_attrs_define
class UpdateAirbnbListingFeesResponse200:
    """ 
        Attributes:
            listing_id (str):  Example: 98765.
            fees (list[UpdateAirbnbListingFeesResponse200FeesItem]): The listing's fees as Airbnb holds them after the write
                (read back from Airbnb).
     """

    listing_id: str
    fees: list[UpdateAirbnbListingFeesResponse200FeesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_listing_fees_response_200_fees_item import UpdateAirbnbListingFeesResponse200FeesItem
        listing_id = self.listing_id

        fees = []
        for fees_item_data in self.fees:
            fees_item = fees_item_data.to_dict()
            fees.append(fees_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "fees": fees,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_listing_fees_response_200_fees_item import UpdateAirbnbListingFeesResponse200FeesItem
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        fees = []
        _fees = d.pop("fees")
        for fees_item_data in (_fees):
            fees_item = UpdateAirbnbListingFeesResponse200FeesItem.from_dict(fees_item_data)



            fees.append(fees_item)


        update_airbnb_listing_fees_response_200 = cls(
            listing_id=listing_id,
            fees=fees,
        )


        update_airbnb_listing_fees_response_200.additional_properties = d
        return update_airbnb_listing_fees_response_200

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
