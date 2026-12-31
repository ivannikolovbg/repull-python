from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_update_request_cancellation_policy import RatePlanUpdateRequestCancellationPolicy
from ..models.rate_plan_update_request_meal_plan import RatePlanUpdateRequestMealPlan
from ..models.rate_plan_update_request_pricing_type import RatePlanUpdateRequestPricingType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_update_request_derived import RatePlanUpdateRequestDerived
  from ..models.rate_plan_update_request_occupancy_rules import RatePlanUpdateRequestOccupancyRules





T = TypeVar("T", bound="RatePlanUpdateRequest")



@_attrs_define
class RatePlanUpdateRequest:
    """ 
        Attributes:
            name (str | Unset):
            derived (RatePlanUpdateRequestDerived | Unset): Expedia: `{ adjustPercent }` on a derived plan, sent on its own
                (with `confirm` at most). Its parent and kind can't change.
            meal_plan (RatePlanUpdateRequestMealPlan | Unset):
            cancellation_policy (RatePlanUpdateRequestCancellationPolicy | Unset):
            listing_ids (list[int] | Unset): The full set of listings to sell the plan on.
            active (bool | Unset): `false` deactivates, `true` reactivates.
            property_id (str | Unset):
            pricing_type (RatePlanUpdateRequestPricingType | Unset): Booking.com: switch every room-rate of the plan to this
                pricing type. **Booking.com removes the existing prices of each room-rate that changes type** — send `confirm:
                true`, then send the prices again. `obp` and `los` work only where Booking.com has enabled them for the
                property. Example: standard.
            max_occupancy (int | Unset): With `pricingType: "rlo"` only: the occupancy the single price is for (at most the
                room's max adults). Default: the room's max adults. Example: 2.
            confirm (bool | Unset): Required as `true` with a `pricingType` that changes a room-rate: you accept that
                Booking.com removes its prices. Without it the request is refused with `422 confirmation_required` and nothing
                is sent. Expedia: required as `true` with a derived plan's new `adjustPercent` while other plans of the same
                kind on the room type use the old one (Partner Central moves them all).
            occupancy_rules (RatePlanUpdateRequestOccupancyRules | Unset): Sent on its own (with `verify` and `propertyId`
                at most). Booking.com: the rate plan's occupancy rules — prices for fewer guests derived from the full-occupancy
                price. The list REPLACES the rules the rate plan has; `[]` removes them. Read back unless `verify: false`.
                Expedia (property on `pricingModel: occupancy_based`; `per_day` is `422 pricing_model_not_supported`):
                `leadingOccupancy` is the guests the base rate covers and `occupancies` the guest counts above it with
                `additional` growing by one charge per extra guest (`[{persons: 3, additional: 15}, {persons: 4, additional:
                30}]` = 15 per extra guest; `[]` = no charge); percentages and fewer guests than `leadingOccupancy` are refused.
                Read back from Partner Central.
            verify (bool | Unset): With `occupancyRules`: read the rules back off Booking.com. Default: True.
     """

    name: str | Unset = UNSET
    derived: RatePlanUpdateRequestDerived | Unset = UNSET
    meal_plan: RatePlanUpdateRequestMealPlan | Unset = UNSET
    cancellation_policy: RatePlanUpdateRequestCancellationPolicy | Unset = UNSET
    listing_ids: list[int] | Unset = UNSET
    active: bool | Unset = UNSET
    property_id: str | Unset = UNSET
    pricing_type: RatePlanUpdateRequestPricingType | Unset = UNSET
    max_occupancy: int | Unset = UNSET
    confirm: bool | Unset = UNSET
    occupancy_rules: RatePlanUpdateRequestOccupancyRules | Unset = UNSET
    verify: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_update_request_derived import RatePlanUpdateRequestDerived
        from ..models.rate_plan_update_request_occupancy_rules import RatePlanUpdateRequestOccupancyRules
        name = self.name

        derived: dict[str, Any] | Unset = UNSET
        if not isinstance(self.derived, Unset):
            derived = self.derived.to_dict()

        meal_plan: str | Unset = UNSET
        if not isinstance(self.meal_plan, Unset):
            meal_plan = self.meal_plan.value


        cancellation_policy: str | Unset = UNSET
        if not isinstance(self.cancellation_policy, Unset):
            cancellation_policy = self.cancellation_policy.value


        listing_ids: list[int] | Unset = UNSET
        if not isinstance(self.listing_ids, Unset):
            listing_ids = self.listing_ids



        active = self.active

        property_id = self.property_id

        pricing_type: str | Unset = UNSET
        if not isinstance(self.pricing_type, Unset):
            pricing_type = self.pricing_type.value


        max_occupancy = self.max_occupancy

        confirm = self.confirm

        occupancy_rules: dict[str, Any] | Unset = UNSET
        if not isinstance(self.occupancy_rules, Unset):
            occupancy_rules = self.occupancy_rules.to_dict()

        verify = self.verify


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if derived is not UNSET:
            field_dict["derived"] = derived
        if meal_plan is not UNSET:
            field_dict["mealPlan"] = meal_plan
        if cancellation_policy is not UNSET:
            field_dict["cancellationPolicy"] = cancellation_policy
        if listing_ids is not UNSET:
            field_dict["listingIds"] = listing_ids
        if active is not UNSET:
            field_dict["active"] = active
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if pricing_type is not UNSET:
            field_dict["pricingType"] = pricing_type
        if max_occupancy is not UNSET:
            field_dict["maxOccupancy"] = max_occupancy
        if confirm is not UNSET:
            field_dict["confirm"] = confirm
        if occupancy_rules is not UNSET:
            field_dict["occupancyRules"] = occupancy_rules
        if verify is not UNSET:
            field_dict["verify"] = verify

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_update_request_derived import RatePlanUpdateRequestDerived
        from ..models.rate_plan_update_request_occupancy_rules import RatePlanUpdateRequestOccupancyRules
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _derived = d.pop("derived", UNSET)
        derived: RatePlanUpdateRequestDerived | Unset
        if isinstance(_derived,  Unset):
            derived = UNSET
        else:
            derived = RatePlanUpdateRequestDerived.from_dict(_derived)




        _meal_plan = d.pop("mealPlan", UNSET)
        meal_plan: RatePlanUpdateRequestMealPlan | Unset
        if isinstance(_meal_plan,  Unset):
            meal_plan = UNSET
        else:
            meal_plan = RatePlanUpdateRequestMealPlan(_meal_plan)




        _cancellation_policy = d.pop("cancellationPolicy", UNSET)
        cancellation_policy: RatePlanUpdateRequestCancellationPolicy | Unset
        if isinstance(_cancellation_policy,  Unset):
            cancellation_policy = UNSET
        else:
            cancellation_policy = RatePlanUpdateRequestCancellationPolicy(_cancellation_policy)




        listing_ids = cast(list[int], d.pop("listingIds", UNSET))


        active = d.pop("active", UNSET)

        property_id = d.pop("propertyId", UNSET)

        _pricing_type = d.pop("pricingType", UNSET)
        pricing_type: RatePlanUpdateRequestPricingType | Unset
        if isinstance(_pricing_type,  Unset):
            pricing_type = UNSET
        else:
            pricing_type = RatePlanUpdateRequestPricingType(_pricing_type)




        max_occupancy = d.pop("maxOccupancy", UNSET)

        confirm = d.pop("confirm", UNSET)

        _occupancy_rules = d.pop("occupancyRules", UNSET)
        occupancy_rules: RatePlanUpdateRequestOccupancyRules | Unset
        if isinstance(_occupancy_rules,  Unset):
            occupancy_rules = UNSET
        else:
            occupancy_rules = RatePlanUpdateRequestOccupancyRules.from_dict(_occupancy_rules)




        verify = d.pop("verify", UNSET)

        rate_plan_update_request = cls(
            name=name,
            derived=derived,
            meal_plan=meal_plan,
            cancellation_policy=cancellation_policy,
            listing_ids=listing_ids,
            active=active,
            property_id=property_id,
            pricing_type=pricing_type,
            max_occupancy=max_occupancy,
            confirm=confirm,
            occupancy_rules=occupancy_rules,
            verify=verify,
        )


        rate_plan_update_request.additional_properties = d
        return rate_plan_update_request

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
