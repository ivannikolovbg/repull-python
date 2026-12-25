from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.airbnb_optimize_period import AirbnbOptimizePeriod





T = TypeVar("T", bound="AirbnbOptimizeDecisionRequest")



@_attrs_define
class AirbnbOptimizeDecisionRequest:
    """ 
        Example:
            {'activated': True, 'exclusions': [{'start': '2026-09-12', 'end': '2026-09-13'}]}

        Attributes:
            activated (bool): `true` to opt in, `false` to opt out.
            exclusions (list[AirbnbOptimizePeriod] | Unset): Opt-in only: stay nights to keep open on your other channels.
                Each range must be inside the opportunity's `stayPeriod`.
     """

    activated: bool
    exclusions: list[AirbnbOptimizePeriod] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        activated = self.activated

        exclusions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.exclusions, Unset):
            exclusions = []
            for exclusions_item_data in self.exclusions:
                exclusions_item = exclusions_item_data.to_dict()
                exclusions.append(exclusions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "activated": activated,
        })
        if exclusions is not UNSET:
            field_dict["exclusions"] = exclusions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_optimize_period import AirbnbOptimizePeriod
        d = dict(src_dict)
        activated = d.pop("activated")

        _exclusions = d.pop("exclusions", UNSET)
        exclusions: list[AirbnbOptimizePeriod] | Unset = UNSET
        if _exclusions is not UNSET:
            exclusions = []
            for exclusions_item_data in _exclusions:
                exclusions_item = AirbnbOptimizePeriod.from_dict(exclusions_item_data)



                exclusions.append(exclusions_item)


        airbnb_optimize_decision_request = cls(
            activated=activated,
            exclusions=exclusions,
        )


        airbnb_optimize_decision_request.additional_properties = d
        return airbnb_optimize_decision_request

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
