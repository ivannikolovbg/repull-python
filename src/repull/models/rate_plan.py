from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_channel import RatePlanChannel
from ..models.rate_plan_managed_by import RatePlanManagedBy
from ..models.rate_plan_meal_plan_type_1 import RatePlanMealPlanType1
from ..models.rate_plan_meal_plan_type_2_type_1 import RatePlanMealPlanType2Type1
from ..models.rate_plan_meal_plan_type_3_type_1 import RatePlanMealPlanType3Type1
from ..models.rate_plan_pricing_model_type_1 import RatePlanPricingModelType1
from ..models.rate_plan_pricing_model_type_2_type_1 import RatePlanPricingModelType2Type1
from ..models.rate_plan_pricing_model_type_3_type_1 import RatePlanPricingModelType3Type1
from ..models.rate_plan_pricing_type_type_1 import RatePlanPricingTypeType1
from ..models.rate_plan_pricing_type_type_2_type_1 import RatePlanPricingTypeType2Type1
from ..models.rate_plan_pricing_type_type_3_type_1 import RatePlanPricingTypeType3Type1
from ..models.rate_plan_scope import RatePlanScope
from ..models.rate_plan_type import RatePlanType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_cancellation_policy_type_0 import RatePlanCancellationPolicyType0
  from ..models.rate_plan_derived_type_0 import RatePlanDerivedType0
  from ..models.rate_plan_expedia import RatePlanExpedia
  from ..models.rate_plan_occupancy_rules import RatePlanOccupancyRules
  from ..models.rate_plan_pricing_type_change import RatePlanPricingTypeChange
  from ..models.rate_plan_rooms_item import RatePlanRoomsItem





T = TypeVar("T", bound="RatePlan")



@_attrs_define
class RatePlan:
    """ A Booking.com or Expedia rate plan.

        Attributes:
            id (str | Unset): Channel and channel id. The same value as `financials.ratePlan.id` on reservations. Example:
                booking:30000003.
            channel (RatePlanChannel | Unset):
            channel_rate_plan_id (str | Unset): The id on the channel (Booking.com: the `rateId` of availability writes).
                Example: 30000003.
            name (None | str | Unset):
            type_ (RatePlanType | Unset):
            active (bool | Unset):
            scope (RatePlanScope | Unset): Booking.com plans belong to the property and are sold on the rooms in `rooms`;
                Expedia plans belong to one room type.
            property_id (str | Unset): Booking.com Hotel ID / Expedia property id.
            derived (None | RatePlanDerivedType0 | Unset):
            also_changed (list[str] | Unset): Expedia, only on the answer to a derived-plan write that changed the discount:
                the other plans of the same kind on the room type, which Partner Central moved to the same discount.
            also_created (list[str] | Unset): Expedia, only on the answer to a create of a `non_refundable` derived plan:
                the other plans Partner Central made with it (the non-refundable copy of the room type's package plan).
            already_existed (bool | Unset): Expedia, only on the answer to a derived-plan create that Partner Central
                already held at that discount (a retried request): the existing plan is returned with `200` and nothing was
                written.
            cancellation_policy (None | RatePlanCancellationPolicyType0 | Unset):
            meal_plan (None | RatePlanMealPlanType1 | RatePlanMealPlanType2Type1 | RatePlanMealPlanType3Type1 | Unset):
            rooms (list[RatePlanRoomsItem] | Unset):
            pricing_type (None | RatePlanPricingTypeType1 | RatePlanPricingTypeType2Type1 | RatePlanPricingTypeType3Type1 |
                Unset): Booking.com: the pricing type of the plan's room-rates; `mixed` when its rooms differ, null when it is
                sold on none. Change it with PATCH `pricingType`.
            pricing_model (None | RatePlanPricingModelType1 | RatePlanPricingModelType2Type1 |
                RatePlanPricingModelType3Type1 | Unset): Expedia: how the property prices — `per_day` (one rate per night for
                the guests the plan includes) or `occupancy_based` (a rate per guest count: `occupancyPrices` on `PUT
                /v1/availability/{propertyId}`). Set per property in Partner Central. Null when Partner Central did not say.
            occupancy_rules (RatePlanOccupancyRules | Unset): Expedia, only on the answer to a PATCH with `occupancyRules`:
                what the plan now holds.
            pricing_type_change (RatePlanPricingTypeChange | Unset): Only on the answer to a PATCH that sent `pricingType`:
                what changed on each room. Booking.com removes a room-rate's prices when its pricing type changes, so
                `pricesRemoved: true` means the prices must be sent again.
            is_calendar_plan (bool | Unset): The plan the listing calendar prices. It can't be deactivated, unlinked or made
                derived.
            managed_by (RatePlanManagedBy | Unset): `api`: created through the API. `channel`: made on the channel
                (Extranet, Partner Central) or the listing's own plan.
            warnings (list[str] | Unset):
            expedia (RatePlanExpedia | Unset): Expedia only: the plan as Partner Central states it.
     """

    id: str | Unset = UNSET
    channel: RatePlanChannel | Unset = UNSET
    channel_rate_plan_id: str | Unset = UNSET
    name: None | str | Unset = UNSET
    type_: RatePlanType | Unset = UNSET
    active: bool | Unset = UNSET
    scope: RatePlanScope | Unset = UNSET
    property_id: str | Unset = UNSET
    derived: None | RatePlanDerivedType0 | Unset = UNSET
    also_changed: list[str] | Unset = UNSET
    also_created: list[str] | Unset = UNSET
    already_existed: bool | Unset = UNSET
    cancellation_policy: None | RatePlanCancellationPolicyType0 | Unset = UNSET
    meal_plan: None | RatePlanMealPlanType1 | RatePlanMealPlanType2Type1 | RatePlanMealPlanType3Type1 | Unset = UNSET
    rooms: list[RatePlanRoomsItem] | Unset = UNSET
    pricing_type: None | RatePlanPricingTypeType1 | RatePlanPricingTypeType2Type1 | RatePlanPricingTypeType3Type1 | Unset = UNSET
    pricing_model: None | RatePlanPricingModelType1 | RatePlanPricingModelType2Type1 | RatePlanPricingModelType3Type1 | Unset = UNSET
    occupancy_rules: RatePlanOccupancyRules | Unset = UNSET
    pricing_type_change: RatePlanPricingTypeChange | Unset = UNSET
    is_calendar_plan: bool | Unset = UNSET
    managed_by: RatePlanManagedBy | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    expedia: RatePlanExpedia | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_cancellation_policy_type_0 import RatePlanCancellationPolicyType0
        from ..models.rate_plan_derived_type_0 import RatePlanDerivedType0
        from ..models.rate_plan_expedia import RatePlanExpedia
        from ..models.rate_plan_occupancy_rules import RatePlanOccupancyRules
        from ..models.rate_plan_pricing_type_change import RatePlanPricingTypeChange
        from ..models.rate_plan_rooms_item import RatePlanRoomsItem
        id = self.id

        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        channel_rate_plan_id = self.channel_rate_plan_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value


        active = self.active

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value


        property_id = self.property_id

        derived: dict[str, Any] | None | Unset
        if isinstance(self.derived, Unset):
            derived = UNSET
        elif isinstance(self.derived, RatePlanDerivedType0):
            derived = self.derived.to_dict()
        else:
            derived = self.derived

        also_changed: list[str] | Unset = UNSET
        if not isinstance(self.also_changed, Unset):
            also_changed = self.also_changed



        also_created: list[str] | Unset = UNSET
        if not isinstance(self.also_created, Unset):
            also_created = self.also_created



        already_existed = self.already_existed

        cancellation_policy: dict[str, Any] | None | Unset
        if isinstance(self.cancellation_policy, Unset):
            cancellation_policy = UNSET
        elif isinstance(self.cancellation_policy, RatePlanCancellationPolicyType0):
            cancellation_policy = self.cancellation_policy.to_dict()
        else:
            cancellation_policy = self.cancellation_policy

        meal_plan: None | str | Unset
        if isinstance(self.meal_plan, Unset):
            meal_plan = UNSET
        elif isinstance(self.meal_plan, RatePlanMealPlanType1):
            meal_plan = self.meal_plan.value
        elif isinstance(self.meal_plan, RatePlanMealPlanType2Type1):
            meal_plan = self.meal_plan.value
        elif isinstance(self.meal_plan, RatePlanMealPlanType3Type1):
            meal_plan = self.meal_plan.value
        else:
            meal_plan = self.meal_plan

        rooms: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rooms, Unset):
            rooms = []
            for rooms_item_data in self.rooms:
                rooms_item = rooms_item_data.to_dict()
                rooms.append(rooms_item)



        pricing_type: None | str | Unset
        if isinstance(self.pricing_type, Unset):
            pricing_type = UNSET
        elif isinstance(self.pricing_type, RatePlanPricingTypeType1):
            pricing_type = self.pricing_type.value
        elif isinstance(self.pricing_type, RatePlanPricingTypeType2Type1):
            pricing_type = self.pricing_type.value
        elif isinstance(self.pricing_type, RatePlanPricingTypeType3Type1):
            pricing_type = self.pricing_type.value
        else:
            pricing_type = self.pricing_type

        pricing_model: None | str | Unset
        if isinstance(self.pricing_model, Unset):
            pricing_model = UNSET
        elif isinstance(self.pricing_model, RatePlanPricingModelType1):
            pricing_model = self.pricing_model.value
        elif isinstance(self.pricing_model, RatePlanPricingModelType2Type1):
            pricing_model = self.pricing_model.value
        elif isinstance(self.pricing_model, RatePlanPricingModelType3Type1):
            pricing_model = self.pricing_model.value
        else:
            pricing_model = self.pricing_model

        occupancy_rules: dict[str, Any] | Unset = UNSET
        if not isinstance(self.occupancy_rules, Unset):
            occupancy_rules = self.occupancy_rules.to_dict()

        pricing_type_change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pricing_type_change, Unset):
            pricing_type_change = self.pricing_type_change.to_dict()

        is_calendar_plan = self.is_calendar_plan

        managed_by: str | Unset = UNSET
        if not isinstance(self.managed_by, Unset):
            managed_by = self.managed_by.value


        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings



        expedia: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expedia, Unset):
            expedia = self.expedia.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if channel is not UNSET:
            field_dict["channel"] = channel
        if channel_rate_plan_id is not UNSET:
            field_dict["channelRatePlanId"] = channel_rate_plan_id
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if active is not UNSET:
            field_dict["active"] = active
        if scope is not UNSET:
            field_dict["scope"] = scope
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if derived is not UNSET:
            field_dict["derived"] = derived
        if also_changed is not UNSET:
            field_dict["alsoChanged"] = also_changed
        if also_created is not UNSET:
            field_dict["alsoCreated"] = also_created
        if already_existed is not UNSET:
            field_dict["alreadyExisted"] = already_existed
        if cancellation_policy is not UNSET:
            field_dict["cancellationPolicy"] = cancellation_policy
        if meal_plan is not UNSET:
            field_dict["mealPlan"] = meal_plan
        if rooms is not UNSET:
            field_dict["rooms"] = rooms
        if pricing_type is not UNSET:
            field_dict["pricingType"] = pricing_type
        if pricing_model is not UNSET:
            field_dict["pricingModel"] = pricing_model
        if occupancy_rules is not UNSET:
            field_dict["occupancyRules"] = occupancy_rules
        if pricing_type_change is not UNSET:
            field_dict["pricingTypeChange"] = pricing_type_change
        if is_calendar_plan is not UNSET:
            field_dict["isCalendarPlan"] = is_calendar_plan
        if managed_by is not UNSET:
            field_dict["managedBy"] = managed_by
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if expedia is not UNSET:
            field_dict["expedia"] = expedia

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_cancellation_policy_type_0 import RatePlanCancellationPolicyType0
        from ..models.rate_plan_derived_type_0 import RatePlanDerivedType0
        from ..models.rate_plan_expedia import RatePlanExpedia
        from ..models.rate_plan_occupancy_rules import RatePlanOccupancyRules
        from ..models.rate_plan_pricing_type_change import RatePlanPricingTypeChange
        from ..models.rate_plan_rooms_item import RatePlanRoomsItem
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _channel = d.pop("channel", UNSET)
        channel: RatePlanChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = RatePlanChannel(_channel)




        channel_rate_plan_id = d.pop("channelRatePlanId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _type_ = d.pop("type", UNSET)
        type_: RatePlanType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = RatePlanType(_type_)




        active = d.pop("active", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: RatePlanScope | Unset
        if isinstance(_scope,  Unset):
            scope = UNSET
        else:
            scope = RatePlanScope(_scope)




        property_id = d.pop("propertyId", UNSET)

        def _parse_derived(data: object) -> None | RatePlanDerivedType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                derived_type_0 = RatePlanDerivedType0.from_dict(data)



                return derived_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RatePlanDerivedType0 | Unset, data)

        derived = _parse_derived(d.pop("derived", UNSET))


        also_changed = cast(list[str], d.pop("alsoChanged", UNSET))


        also_created = cast(list[str], d.pop("alsoCreated", UNSET))


        already_existed = d.pop("alreadyExisted", UNSET)

        def _parse_cancellation_policy(data: object) -> None | RatePlanCancellationPolicyType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cancellation_policy_type_0 = RatePlanCancellationPolicyType0.from_dict(data)



                return cancellation_policy_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RatePlanCancellationPolicyType0 | Unset, data)

        cancellation_policy = _parse_cancellation_policy(d.pop("cancellationPolicy", UNSET))


        def _parse_meal_plan(data: object) -> None | RatePlanMealPlanType1 | RatePlanMealPlanType2Type1 | RatePlanMealPlanType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                meal_plan_type_1 = RatePlanMealPlanType1(data)



                return meal_plan_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                meal_plan_type_2_type_1 = RatePlanMealPlanType2Type1(data)



                return meal_plan_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                meal_plan_type_3_type_1 = RatePlanMealPlanType3Type1(data)



                return meal_plan_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RatePlanMealPlanType1 | RatePlanMealPlanType2Type1 | RatePlanMealPlanType3Type1 | Unset, data)

        meal_plan = _parse_meal_plan(d.pop("mealPlan", UNSET))


        _rooms = d.pop("rooms", UNSET)
        rooms: list[RatePlanRoomsItem] | Unset = UNSET
        if _rooms is not UNSET:
            rooms = []
            for rooms_item_data in _rooms:
                rooms_item = RatePlanRoomsItem.from_dict(rooms_item_data)



                rooms.append(rooms_item)


        def _parse_pricing_type(data: object) -> None | RatePlanPricingTypeType1 | RatePlanPricingTypeType2Type1 | RatePlanPricingTypeType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_type_type_1 = RatePlanPricingTypeType1(data)



                return pricing_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_type_type_2_type_1 = RatePlanPricingTypeType2Type1(data)



                return pricing_type_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_type_type_3_type_1 = RatePlanPricingTypeType3Type1(data)



                return pricing_type_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RatePlanPricingTypeType1 | RatePlanPricingTypeType2Type1 | RatePlanPricingTypeType3Type1 | Unset, data)

        pricing_type = _parse_pricing_type(d.pop("pricingType", UNSET))


        def _parse_pricing_model(data: object) -> None | RatePlanPricingModelType1 | RatePlanPricingModelType2Type1 | RatePlanPricingModelType3Type1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_model_type_1 = RatePlanPricingModelType1(data)



                return pricing_model_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_model_type_2_type_1 = RatePlanPricingModelType2Type1(data)



                return pricing_model_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pricing_model_type_3_type_1 = RatePlanPricingModelType3Type1(data)



                return pricing_model_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RatePlanPricingModelType1 | RatePlanPricingModelType2Type1 | RatePlanPricingModelType3Type1 | Unset, data)

        pricing_model = _parse_pricing_model(d.pop("pricingModel", UNSET))


        _occupancy_rules = d.pop("occupancyRules", UNSET)
        occupancy_rules: RatePlanOccupancyRules | Unset
        if isinstance(_occupancy_rules,  Unset):
            occupancy_rules = UNSET
        else:
            occupancy_rules = RatePlanOccupancyRules.from_dict(_occupancy_rules)




        _pricing_type_change = d.pop("pricingTypeChange", UNSET)
        pricing_type_change: RatePlanPricingTypeChange | Unset
        if isinstance(_pricing_type_change,  Unset):
            pricing_type_change = UNSET
        else:
            pricing_type_change = RatePlanPricingTypeChange.from_dict(_pricing_type_change)




        is_calendar_plan = d.pop("isCalendarPlan", UNSET)

        _managed_by = d.pop("managedBy", UNSET)
        managed_by: RatePlanManagedBy | Unset
        if isinstance(_managed_by,  Unset):
            managed_by = UNSET
        else:
            managed_by = RatePlanManagedBy(_managed_by)




        warnings = cast(list[str], d.pop("warnings", UNSET))


        _expedia = d.pop("expedia", UNSET)
        expedia: RatePlanExpedia | Unset
        if isinstance(_expedia,  Unset):
            expedia = UNSET
        else:
            expedia = RatePlanExpedia.from_dict(_expedia)




        rate_plan = cls(
            id=id,
            channel=channel,
            channel_rate_plan_id=channel_rate_plan_id,
            name=name,
            type_=type_,
            active=active,
            scope=scope,
            property_id=property_id,
            derived=derived,
            also_changed=also_changed,
            also_created=also_created,
            already_existed=already_existed,
            cancellation_policy=cancellation_policy,
            meal_plan=meal_plan,
            rooms=rooms,
            pricing_type=pricing_type,
            pricing_model=pricing_model,
            occupancy_rules=occupancy_rules,
            pricing_type_change=pricing_type_change,
            is_calendar_plan=is_calendar_plan,
            managed_by=managed_by,
            warnings=warnings,
            expedia=expedia,
        )


        rate_plan.additional_properties = d
        return rate_plan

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
