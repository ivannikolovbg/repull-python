from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_optimize_decision_result import AirbnbOptimizeDecisionResult





T = TypeVar("T", bound="AirbnbOptimizeDecisionResponse")



@_attrs_define
class AirbnbOptimizeDecisionResponse:
    """ 
        Attributes:
            data (AirbnbOptimizeDecisionResult | Unset):
            warning (str | Unset): Only on `202`: Airbnb has the opt-in, but the nights are not closed on every other
                channel yet. Repull keeps trying every hour.
     """

    data: AirbnbOptimizeDecisionResult | Unset = UNSET
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_decision_result import AirbnbOptimizeDecisionResult
        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

        warning = self.warning


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if data is not UNSET:
            field_dict["data"] = data
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_decision_result import AirbnbOptimizeDecisionResult
        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: AirbnbOptimizeDecisionResult | Unset
        if isinstance(_data,  Unset):
            data = UNSET
        else:
            data = AirbnbOptimizeDecisionResult.from_dict(_data)




        warning = d.pop("warning", UNSET)

        airbnb_optimize_decision_response = cls(
            data=data,
            warning=warning,
        )


        airbnb_optimize_decision_response.additional_properties = d
        return airbnb_optimize_decision_response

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
