from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.booking_bulk_verify_hotel_result import BookingBulkVerifyHotelResult
  from ..models.booking_bulk_verify_hotels_response_counts import BookingBulkVerifyHotelsResponseCounts





T = TypeVar("T", bound="BookingBulkVerifyHotelsResponse")



@_attrs_define
class BookingBulkVerifyHotelsResponse:
    """ Bulk claim answer: one result per Hotel ID, in the order sent.

        Attributes:
            results (list[BookingBulkVerifyHotelResult]):
            counts (BookingBulkVerifyHotelsResponseCounts): How many Hotel IDs ended in each status.
     """

    results: list[BookingBulkVerifyHotelResult]
    counts: BookingBulkVerifyHotelsResponseCounts
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_bulk_verify_hotel_result import BookingBulkVerifyHotelResult
        from ..models.booking_bulk_verify_hotels_response_counts import BookingBulkVerifyHotelsResponseCounts
        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)



        counts = self.counts.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "results": results,
            "counts": counts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_bulk_verify_hotel_result import BookingBulkVerifyHotelResult
        from ..models.booking_bulk_verify_hotels_response_counts import BookingBulkVerifyHotelsResponseCounts
        d = dict(src_dict)
        results = []
        _results = d.pop("results")
        for results_item_data in (_results):
            results_item = BookingBulkVerifyHotelResult.from_dict(results_item_data)



            results.append(results_item)


        counts = BookingBulkVerifyHotelsResponseCounts.from_dict(d.pop("counts"))




        booking_bulk_verify_hotels_response = cls(
            results=results,
            counts=counts,
        )


        booking_bulk_verify_hotels_response.additional_properties = d
        return booking_bulk_verify_hotels_response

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
