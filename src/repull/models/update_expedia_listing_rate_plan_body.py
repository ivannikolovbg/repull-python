from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_expedia_listing_rate_plan_body_advance_booking_type_0 import UpdateExpediaListingRatePlanBodyAdvanceBookingType0





T = TypeVar("T", bound="UpdateExpediaListingRatePlanBody")



@_attrs_define
class UpdateExpediaListingRatePlanBody:
    """ 
        Attributes:
            name (str | Unset):
            base_rate (float | Unset):
            occupants (int | Unset):
            cancel_policy_id (str | Unset):
            min_stay (int | None | Unset):
            max_stay (int | None | Unset):
            advance_booking (None | Unset | UpdateExpediaListingRatePlanBodyAdvanceBookingType0):
            members_only (bool | Unset):
            mobile_only (bool | Unset):
            breakfast (bool | Unset):
            value_adds (list[str] | Unset):
            package_discount (float | Unset):
     """

    name: str | Unset = UNSET
    base_rate: float | Unset = UNSET
    occupants: int | Unset = UNSET
    cancel_policy_id: str | Unset = UNSET
    min_stay: int | None | Unset = UNSET
    max_stay: int | None | Unset = UNSET
    advance_booking: None | Unset | UpdateExpediaListingRatePlanBodyAdvanceBookingType0 = UNSET
    members_only: bool | Unset = UNSET
    mobile_only: bool | Unset = UNSET
    breakfast: bool | Unset = UNSET
    value_adds: list[str] | Unset = UNSET
    package_discount: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_expedia_listing_rate_plan_body_advance_booking_type_0 import UpdateExpediaListingRatePlanBodyAdvanceBookingType0
        name = self.name

        base_rate = self.base_rate

        occupants = self.occupants

        cancel_policy_id = self.cancel_policy_id

        min_stay: int | None | Unset
        if isinstance(self.min_stay, Unset):
            min_stay = UNSET
        else:
            min_stay = self.min_stay

        max_stay: int | None | Unset
        if isinstance(self.max_stay, Unset):
            max_stay = UNSET
        else:
            max_stay = self.max_stay

        advance_booking: dict[str, Any] | None | Unset
        if isinstance(self.advance_booking, Unset):
            advance_booking = UNSET
        elif isinstance(self.advance_booking, UpdateExpediaListingRatePlanBodyAdvanceBookingType0):
            advance_booking = self.advance_booking.to_dict()
        else:
            advance_booking = self.advance_booking

        members_only = self.members_only

        mobile_only = self.mobile_only

        breakfast = self.breakfast

        value_adds: list[str] | Unset = UNSET
        if not isinstance(self.value_adds, Unset):
            value_adds = self.value_adds



        package_discount = self.package_discount


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if base_rate is not UNSET:
            field_dict["baseRate"] = base_rate
        if occupants is not UNSET:
            field_dict["occupants"] = occupants
        if cancel_policy_id is not UNSET:
            field_dict["cancelPolicyId"] = cancel_policy_id
        if min_stay is not UNSET:
            field_dict["minStay"] = min_stay
        if max_stay is not UNSET:
            field_dict["maxStay"] = max_stay
        if advance_booking is not UNSET:
            field_dict["advanceBooking"] = advance_booking
        if members_only is not UNSET:
            field_dict["membersOnly"] = members_only
        if mobile_only is not UNSET:
            field_dict["mobileOnly"] = mobile_only
        if breakfast is not UNSET:
            field_dict["breakfast"] = breakfast
        if value_adds is not UNSET:
            field_dict["valueAdds"] = value_adds
        if package_discount is not UNSET:
            field_dict["packageDiscount"] = package_discount

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_expedia_listing_rate_plan_body_advance_booking_type_0 import UpdateExpediaListingRatePlanBodyAdvanceBookingType0
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        base_rate = d.pop("baseRate", UNSET)

        occupants = d.pop("occupants", UNSET)

        cancel_policy_id = d.pop("cancelPolicyId", UNSET)

        def _parse_min_stay(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_stay = _parse_min_stay(d.pop("minStay", UNSET))


        def _parse_max_stay(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_stay = _parse_max_stay(d.pop("maxStay", UNSET))


        def _parse_advance_booking(data: object) -> None | Unset | UpdateExpediaListingRatePlanBodyAdvanceBookingType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                advance_booking_type_0 = UpdateExpediaListingRatePlanBodyAdvanceBookingType0.from_dict(data)



                return advance_booking_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateExpediaListingRatePlanBodyAdvanceBookingType0, data)

        advance_booking = _parse_advance_booking(d.pop("advanceBooking", UNSET))


        members_only = d.pop("membersOnly", UNSET)

        mobile_only = d.pop("mobileOnly", UNSET)

        breakfast = d.pop("breakfast", UNSET)

        value_adds = cast(list[str], d.pop("valueAdds", UNSET))


        package_discount = d.pop("packageDiscount", UNSET)

        update_expedia_listing_rate_plan_body = cls(
            name=name,
            base_rate=base_rate,
            occupants=occupants,
            cancel_policy_id=cancel_policy_id,
            min_stay=min_stay,
            max_stay=max_stay,
            advance_booking=advance_booking,
            members_only=members_only,
            mobile_only=mobile_only,
            breakfast=breakfast,
            value_adds=value_adds,
            package_discount=package_discount,
        )

        return update_expedia_listing_rate_plan_body

