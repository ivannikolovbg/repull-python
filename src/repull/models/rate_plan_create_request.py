from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_create_request_cancellation_policy import RatePlanCreateRequestCancellationPolicy
from ..models.rate_plan_create_request_channel import RatePlanCreateRequestChannel
from ..models.rate_plan_create_request_meal_plan import RatePlanCreateRequestMealPlan
from ..models.rate_plan_create_request_type import RatePlanCreateRequestType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_create_request_derived import RatePlanCreateRequestDerived





T = TypeVar("T", bound="RatePlanCreateRequest")



@_attrs_define
class RatePlanCreateRequest:
    """ 
        Attributes:
            channel (RatePlanCreateRequestChannel):
            name (str):
            type_ (RatePlanCreateRequestType | Unset): Default: `derived` when `derived` is sent, else `standalone`.
            derived (RatePlanCreateRequestDerived | Unset):
            confirm (bool | Unset): Expedia derived plans: Partner Central keeps one discount per kind and room type, so a
                discount that differs from the one the room type's other plans of that kind use changes them too. Send `true` to
                go ahead; without it that write is `422 confirmation_required` and nothing is sent.
            meal_plan (RatePlanCreateRequestMealPlan | Unset):
            cancellation_policy (RatePlanCreateRequestCancellationPolicy | Unset): Booking.com. Without it a plan uses its
                parent's (derived) or the calendar plan's policy.
            listing_ids (list[int] | Unset): Booking.com: listings (rooms of the same property) to sell the plan on.
                Default: this listing.
            property_id (str | Unset): Booking.com Hotel ID, when the listing is on several.
            base_rate (float | Unset): Expedia: the nightly rate.
     """

    channel: RatePlanCreateRequestChannel
    name: str
    type_: RatePlanCreateRequestType | Unset = UNSET
    derived: RatePlanCreateRequestDerived | Unset = UNSET
    confirm: bool | Unset = UNSET
    meal_plan: RatePlanCreateRequestMealPlan | Unset = UNSET
    cancellation_policy: RatePlanCreateRequestCancellationPolicy | Unset = UNSET
    listing_ids: list[int] | Unset = UNSET
    property_id: str | Unset = UNSET
    base_rate: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_create_request_derived import RatePlanCreateRequestDerived
        channel = self.channel.value

        name = self.name

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value


        derived: dict[str, Any] | Unset = UNSET
        if not isinstance(self.derived, Unset):
            derived = self.derived.to_dict()

        confirm = self.confirm

        meal_plan: str | Unset = UNSET
        if not isinstance(self.meal_plan, Unset):
            meal_plan = self.meal_plan.value


        cancellation_policy: str | Unset = UNSET
        if not isinstance(self.cancellation_policy, Unset):
            cancellation_policy = self.cancellation_policy.value


        listing_ids: list[int] | Unset = UNSET
        if not isinstance(self.listing_ids, Unset):
            listing_ids = self.listing_ids



        property_id = self.property_id

        base_rate = self.base_rate


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "channel": channel,
            "name": name,
        })
        if type_ is not UNSET:
            field_dict["type"] = type_
        if derived is not UNSET:
            field_dict["derived"] = derived
        if confirm is not UNSET:
            field_dict["confirm"] = confirm
        if meal_plan is not UNSET:
            field_dict["mealPlan"] = meal_plan
        if cancellation_policy is not UNSET:
            field_dict["cancellationPolicy"] = cancellation_policy
        if listing_ids is not UNSET:
            field_dict["listingIds"] = listing_ids
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if base_rate is not UNSET:
            field_dict["baseRate"] = base_rate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_create_request_derived import RatePlanCreateRequestDerived
        d = dict(src_dict)
        channel = RatePlanCreateRequestChannel(d.pop("channel"))




        name = d.pop("name")

        _type_ = d.pop("type", UNSET)
        type_: RatePlanCreateRequestType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = RatePlanCreateRequestType(_type_)




        _derived = d.pop("derived", UNSET)
        derived: RatePlanCreateRequestDerived | Unset
        if isinstance(_derived,  Unset):
            derived = UNSET
        else:
            derived = RatePlanCreateRequestDerived.from_dict(_derived)




        confirm = d.pop("confirm", UNSET)

        _meal_plan = d.pop("mealPlan", UNSET)
        meal_plan: RatePlanCreateRequestMealPlan | Unset
        if isinstance(_meal_plan,  Unset):
            meal_plan = UNSET
        else:
            meal_plan = RatePlanCreateRequestMealPlan(_meal_plan)




        _cancellation_policy = d.pop("cancellationPolicy", UNSET)
        cancellation_policy: RatePlanCreateRequestCancellationPolicy | Unset
        if isinstance(_cancellation_policy,  Unset):
            cancellation_policy = UNSET
        else:
            cancellation_policy = RatePlanCreateRequestCancellationPolicy(_cancellation_policy)




        listing_ids = cast(list[int], d.pop("listingIds", UNSET))


        property_id = d.pop("propertyId", UNSET)

        base_rate = d.pop("baseRate", UNSET)

        rate_plan_create_request = cls(
            channel=channel,
            name=name,
            type_=type_,
            derived=derived,
            confirm=confirm,
            meal_plan=meal_plan,
            cancellation_policy=cancellation_policy,
            listing_ids=listing_ids,
            property_id=property_id,
            base_rate=base_rate,
        )


        rate_plan_create_request.additional_properties = d
        return rate_plan_create_request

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
