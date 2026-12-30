from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_update_request_occupancy_rules_occupancies_item import RatePlanUpdateRequestOccupancyRulesOccupanciesItem





T = TypeVar("T", bound="RatePlanUpdateRequestOccupancyRules")



@_attrs_define
class RatePlanUpdateRequestOccupancyRules:
    """ Sent on its own (with `verify` and `propertyId` at most). Booking.com: the rate plan's occupancy rules — prices for
    fewer guests derived from the full-occupancy price. The list REPLACES the rules the rate plan has; `[]` removes
    them. Read back unless `verify: false`. Expedia (property on `pricingModel: occupancy_based`; `per_day` is `422
    pricing_model_not_supported`): `leadingOccupancy` is the guests the base rate covers and `occupancies` the guest
    counts above it with `additional` growing by one charge per extra guest (`[{persons: 3, additional: 15}, {persons:
    4, additional: 30}]` = 15 per extra guest; `[]` = no charge); percentages and fewer guests than `leadingOccupancy`
    are refused. Read back from Partner Central.

        Attributes:
            leading_occupancy (int): The guest count the nightly price is for: the rate plan's `maxPersons`. Any other value
                is refused, because Booking.com would drop every nightly price on the rate plan.
            occupancies (list[RatePlanUpdateRequestOccupancyRulesOccupanciesItem]):
     """

    leading_occupancy: int
    occupancies: list[RatePlanUpdateRequestOccupancyRulesOccupanciesItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_update_request_occupancy_rules_occupancies_item import RatePlanUpdateRequestOccupancyRulesOccupanciesItem
        leading_occupancy = self.leading_occupancy

        occupancies = []
        for occupancies_item_data in self.occupancies:
            occupancies_item = occupancies_item_data.to_dict()
            occupancies.append(occupancies_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "leadingOccupancy": leading_occupancy,
            "occupancies": occupancies,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_update_request_occupancy_rules_occupancies_item import RatePlanUpdateRequestOccupancyRulesOccupanciesItem
        d = dict(src_dict)
        leading_occupancy = d.pop("leadingOccupancy")

        occupancies = []
        _occupancies = d.pop("occupancies")
        for occupancies_item_data in (_occupancies):
            occupancies_item = RatePlanUpdateRequestOccupancyRulesOccupanciesItem.from_dict(occupancies_item_data)



            occupancies.append(occupancies_item)


        rate_plan_update_request_occupancy_rules = cls(
            leading_occupancy=leading_occupancy,
            occupancies=occupancies,
        )


        rate_plan_update_request_occupancy_rules.additional_properties = d
        return rate_plan_update_request_occupancy_rules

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
