from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.delete_booking_listing_photos_response_200_data_results_item import DeleteBookingListingPhotosResponse200DataResultsItem





T = TypeVar("T", bound="DeleteBookingListingPhotosResponse200Data")



@_attrs_define
class DeleteBookingListingPhotosResponse200Data:
    """ 
        Attributes:
            deleted (list[str] | Unset):
            results (list[DeleteBookingListingPhotosResponse200DataResultsItem] | Unset):
     """

    deleted: list[str] | Unset = UNSET
    results: list[DeleteBookingListingPhotosResponse200DataResultsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.delete_booking_listing_photos_response_200_data_results_item import DeleteBookingListingPhotosResponse200DataResultsItem
        deleted: list[str] | Unset = UNSET
        if not isinstance(self.deleted, Unset):
            deleted = self.deleted



        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if deleted is not UNSET:
            field_dict["deleted"] = deleted
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delete_booking_listing_photos_response_200_data_results_item import DeleteBookingListingPhotosResponse200DataResultsItem
        d = dict(src_dict)
        deleted = cast(list[str], d.pop("deleted", UNSET))


        _results = d.pop("results", UNSET)
        results: list[DeleteBookingListingPhotosResponse200DataResultsItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = DeleteBookingListingPhotosResponse200DataResultsItem.from_dict(results_item_data)



                results.append(results_item)


        delete_booking_listing_photos_response_200_data = cls(
            deleted=deleted,
            results=results,
        )


        delete_booking_listing_photos_response_200_data.additional_properties = d
        return delete_booking_listing_photos_response_200_data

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
