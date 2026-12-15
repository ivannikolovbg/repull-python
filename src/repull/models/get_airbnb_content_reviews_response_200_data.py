from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_airbnb_content_reviews_response_200_data_read_from import GetAirbnbContentReviewsResponse200DataReadFrom
from typing import cast

if TYPE_CHECKING:
  from ..models.get_airbnb_content_reviews_response_200_data_fields_item import GetAirbnbContentReviewsResponse200DataFieldsItem
  from ..models.get_airbnb_content_reviews_response_200_data_summary import GetAirbnbContentReviewsResponse200DataSummary





T = TypeVar("T", bound="GetAirbnbContentReviewsResponse200Data")



@_attrs_define
class GetAirbnbContentReviewsResponse200Data:
    """ 
        Attributes:
            listing_id (str):  Example: 6250.
            airbnb_listing_id (str):  Example: 1287102331028457223.
            read_from (GetAirbnbContentReviewsResponse200DataReadFrom):
            fields (list[GetAirbnbContentReviewsResponse200DataFieldsItem]): One entry per field Airbnb has reviewed. A
                field Airbnb has not reviewed yet is not listed.
            summary (GetAirbnbContentReviewsResponse200DataSummary):
     """

    listing_id: str
    airbnb_listing_id: str
    read_from: GetAirbnbContentReviewsResponse200DataReadFrom
    fields: list[GetAirbnbContentReviewsResponse200DataFieldsItem]
    summary: GetAirbnbContentReviewsResponse200DataSummary
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_airbnb_content_reviews_response_200_data_fields_item import GetAirbnbContentReviewsResponse200DataFieldsItem
        from ..models.get_airbnb_content_reviews_response_200_data_summary import GetAirbnbContentReviewsResponse200DataSummary
        listing_id = self.listing_id

        airbnb_listing_id = self.airbnb_listing_id

        read_from = self.read_from.value

        fields = []
        for fields_item_data in self.fields:
            fields_item = fields_item_data.to_dict()
            fields.append(fields_item)



        summary = self.summary.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "airbnbListingId": airbnb_listing_id,
            "readFrom": read_from,
            "fields": fields,
            "summary": summary,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_airbnb_content_reviews_response_200_data_fields_item import GetAirbnbContentReviewsResponse200DataFieldsItem
        from ..models.get_airbnb_content_reviews_response_200_data_summary import GetAirbnbContentReviewsResponse200DataSummary
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        airbnb_listing_id = d.pop("airbnbListingId")

        read_from = GetAirbnbContentReviewsResponse200DataReadFrom(d.pop("readFrom"))




        fields = []
        _fields = d.pop("fields")
        for fields_item_data in (_fields):
            fields_item = GetAirbnbContentReviewsResponse200DataFieldsItem.from_dict(fields_item_data)



            fields.append(fields_item)


        summary = GetAirbnbContentReviewsResponse200DataSummary.from_dict(d.pop("summary"))




        get_airbnb_content_reviews_response_200_data = cls(
            listing_id=listing_id,
            airbnb_listing_id=airbnb_listing_id,
            read_from=read_from,
            fields=fields,
            summary=summary,
        )


        get_airbnb_content_reviews_response_200_data.additional_properties = d
        return get_airbnb_content_reviews_response_200_data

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
