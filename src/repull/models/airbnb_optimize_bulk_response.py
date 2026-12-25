from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_optimize_bulk_response_data_item import AirbnbOptimizeBulkResponseDataItem
  from ..models.airbnb_optimize_bulk_response_deferred_item import AirbnbOptimizeBulkResponseDeferredItem





T = TypeVar("T", bound="AirbnbOptimizeBulkResponse")



@_attrs_define
class AirbnbOptimizeBulkResponse:
    """ 
        Attributes:
            data (list[AirbnbOptimizeBulkResponseDataItem] | Unset):
            deferred (list[AirbnbOptimizeBulkResponseDeferredItem] | Unset): Items not reached within the call (or skipped
                after Airbnb refused the feature for the whole app). Send them again.
     """

    data: list[AirbnbOptimizeBulkResponseDataItem] | Unset = UNSET
    deferred: list[AirbnbOptimizeBulkResponseDeferredItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_bulk_response_data_item import AirbnbOptimizeBulkResponseDataItem
        from ..models.airbnb_optimize_bulk_response_deferred_item import AirbnbOptimizeBulkResponseDeferredItem
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        deferred: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.deferred, Unset):
            deferred = []
            for deferred_item_data in self.deferred:
                deferred_item = deferred_item_data.to_dict()
                deferred.append(deferred_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if deferred is not UNSET:
            field_dict["deferred"] = deferred

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_bulk_response_data_item import AirbnbOptimizeBulkResponseDataItem
        from ..models.airbnb_optimize_bulk_response_deferred_item import AirbnbOptimizeBulkResponseDeferredItem
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[AirbnbOptimizeBulkResponseDataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = AirbnbOptimizeBulkResponseDataItem.from_dict(data_item_data)



                data.append(data_item)


        _deferred = d.pop("deferred", UNSET)
        deferred: list[AirbnbOptimizeBulkResponseDeferredItem] | Unset = UNSET
        if _deferred is not UNSET:
            deferred = []
            for deferred_item_data in _deferred:
                deferred_item = AirbnbOptimizeBulkResponseDeferredItem.from_dict(deferred_item_data)



                deferred.append(deferred_item)


        airbnb_optimize_bulk_response = cls(
            data=data,
            deferred=deferred,
        )


        airbnb_optimize_bulk_response.additional_properties = d
        return airbnb_optimize_bulk_response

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
