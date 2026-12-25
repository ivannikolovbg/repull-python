from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_optimize_feature import AirbnbOptimizeFeature
  from ..models.airbnb_optimize_workspace_response_data_item import AirbnbOptimizeWorkspaceResponseDataItem
  from ..models.pagination import Pagination





T = TypeVar("T", bound="AirbnbOptimizeWorkspaceResponse")



@_attrs_define
class AirbnbOptimizeWorkspaceResponse:
    """ 
        Attributes:
            data (list[AirbnbOptimizeWorkspaceResponseDataItem] | Unset):
            feature (AirbnbOptimizeFeature | Unset): Whether Airbnb has switched Optimize for Airbnb on. Airbnb enables it
                per Airbnb account; until then there are no opportunities and opting in answers `409 optimize_not_enabled`.
            pagination (Pagination | Unset): Canonical cursor-based pagination envelope. Pass `nextCursor` back as
                `?cursor=` to fetch the next page; stop when `hasMore` is `false`. The cursor is opaque base64 — do not parse or
                construct it by hand.
     """

    data: list[AirbnbOptimizeWorkspaceResponseDataItem] | Unset = UNSET
    feature: AirbnbOptimizeFeature | Unset = UNSET
    pagination: Pagination | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_feature import AirbnbOptimizeFeature
        from ..models.airbnb_optimize_workspace_response_data_item import AirbnbOptimizeWorkspaceResponseDataItem
        from ..models.pagination import Pagination
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)



        feature: dict[str, Any] | Unset = UNSET
        if not isinstance(self.feature, Unset):
            feature = self.feature.to_dict()

        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if feature is not UNSET:
            field_dict["feature"] = feature
        if pagination is not UNSET:
            field_dict["pagination"] = pagination

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_feature import AirbnbOptimizeFeature
        from ..models.airbnb_optimize_workspace_response_data_item import AirbnbOptimizeWorkspaceResponseDataItem
        from ..models.pagination import Pagination
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[AirbnbOptimizeWorkspaceResponseDataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = AirbnbOptimizeWorkspaceResponseDataItem.from_dict(data_item_data)



                data.append(data_item)


        _feature = d.pop("feature", UNSET)
        feature: AirbnbOptimizeFeature | Unset
        if isinstance(_feature,  Unset):
            feature = UNSET
        else:
            feature = AirbnbOptimizeFeature.from_dict(_feature)




        _pagination = d.pop("pagination", UNSET)
        pagination: Pagination | Unset
        if isinstance(_pagination,  Unset):
            pagination = UNSET
        else:
            pagination = Pagination.from_dict(_pagination)




        airbnb_optimize_workspace_response = cls(
            data=data,
            feature=feature,
            pagination=pagination,
        )


        airbnb_optimize_workspace_response.additional_properties = d
        return airbnb_optimize_workspace_response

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
