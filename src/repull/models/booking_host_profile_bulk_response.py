from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_host_profile_bulk_response_results_item import BookingHostProfileBulkResponseResultsItem





T = TypeVar("T", bound="BookingHostProfileBulkResponse")



@_attrs_define
class BookingHostProfileBulkResponse:
    """ 
        Attributes:
            total (int | Unset):  Example: 233.
            applied (int | Unset):  Example: 231.
            failed (int | Unset):  Example: 1.
            skipped (int | Unset):  Example: 1.
            results (list[BookingHostProfileBulkResponseResultsItem] | Unset):
     """

    total: int | Unset = UNSET
    applied: int | Unset = UNSET
    failed: int | Unset = UNSET
    skipped: int | Unset = UNSET
    results: list[BookingHostProfileBulkResponseResultsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_host_profile_bulk_response_results_item import BookingHostProfileBulkResponseResultsItem
        total = self.total

        applied = self.applied

        failed = self.failed

        skipped = self.skipped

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
        if total is not UNSET:
            field_dict["total"] = total
        if applied is not UNSET:
            field_dict["applied"] = applied
        if failed is not UNSET:
            field_dict["failed"] = failed
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_host_profile_bulk_response_results_item import BookingHostProfileBulkResponseResultsItem
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        applied = d.pop("applied", UNSET)

        failed = d.pop("failed", UNSET)

        skipped = d.pop("skipped", UNSET)

        _results = d.pop("results", UNSET)
        results: list[BookingHostProfileBulkResponseResultsItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = BookingHostProfileBulkResponseResultsItem.from_dict(results_item_data)



                results.append(results_item)


        booking_host_profile_bulk_response = cls(
            total=total,
            applied=applied,
            failed=failed,
            skipped=skipped,
            results=results,
        )


        booking_host_profile_bulk_response.additional_properties = d
        return booking_host_profile_bulk_response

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
