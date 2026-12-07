from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.booking_content_policy_rate_plans_item import BookingContentPolicyRatePlansItem





T = TypeVar("T", bound="BookingContentPolicy")



@_attrs_define
class BookingContentPolicy:
    """ One cancellation and prepayment policy of a Booking.com property.

        Attributes:
            id (None | str | Unset): Booking.com policy id — the `policyId` on `GET
                /v1/channels/booking/properties/{id}/rooms` rates. Null for an Extranet policy that no rate plan uses.
            policy_code (int | None | Unset): Booking.com cancellation-policy code (152 = free cancellation at any time, 1 =
                non-refundable, …). Null for Extranet-connected properties, where Booking.com shows the policy's terms instead
                of its code.
            description (None | str | Unset): The cancellation terms, in Booking.com's words.
            prepayment_required (bool | Unset): Whether the guest pays in advance.
            is_default (bool | Unset): The property's general (default) policy.
            name (None | str | Unset): Policy name, e.g. `Flexible - 7 days`. Extranet-connected properties only.
            prepayment_description (None | str | Unset): When and how much the guest prepays, in Booking.com's words.
                Extranet-connected properties only.
            non_refundable (bool | Unset): Extranet-connected properties only.
            rate_plans (list[BookingContentPolicyRatePlansItem] | Unset): The rate plans that use this policy. Extranet-
                connected properties only.
     """

    id: None | str | Unset = UNSET
    policy_code: int | None | Unset = UNSET
    description: None | str | Unset = UNSET
    prepayment_required: bool | Unset = UNSET
    is_default: bool | Unset = UNSET
    name: None | str | Unset = UNSET
    prepayment_description: None | str | Unset = UNSET
    non_refundable: bool | Unset = UNSET
    rate_plans: list[BookingContentPolicyRatePlansItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.booking_content_policy_rate_plans_item import BookingContentPolicyRatePlansItem
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        policy_code: int | None | Unset
        if isinstance(self.policy_code, Unset):
            policy_code = UNSET
        else:
            policy_code = self.policy_code

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        prepayment_required = self.prepayment_required

        is_default = self.is_default

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        prepayment_description: None | str | Unset
        if isinstance(self.prepayment_description, Unset):
            prepayment_description = UNSET
        else:
            prepayment_description = self.prepayment_description

        non_refundable = self.non_refundable

        rate_plans: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rate_plans, Unset):
            rate_plans = []
            for rate_plans_item_data in self.rate_plans:
                rate_plans_item = rate_plans_item_data.to_dict()
                rate_plans.append(rate_plans_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if policy_code is not UNSET:
            field_dict["policyCode"] = policy_code
        if description is not UNSET:
            field_dict["description"] = description
        if prepayment_required is not UNSET:
            field_dict["prepaymentRequired"] = prepayment_required
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if name is not UNSET:
            field_dict["name"] = name
        if prepayment_description is not UNSET:
            field_dict["prepaymentDescription"] = prepayment_description
        if non_refundable is not UNSET:
            field_dict["nonRefundable"] = non_refundable
        if rate_plans is not UNSET:
            field_dict["ratePlans"] = rate_plans

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.booking_content_policy_rate_plans_item import BookingContentPolicyRatePlansItem
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))


        def _parse_policy_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        policy_code = _parse_policy_code(d.pop("policyCode", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        prepayment_required = d.pop("prepaymentRequired", UNSET)

        is_default = d.pop("isDefault", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_prepayment_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prepayment_description = _parse_prepayment_description(d.pop("prepaymentDescription", UNSET))


        non_refundable = d.pop("nonRefundable", UNSET)

        _rate_plans = d.pop("ratePlans", UNSET)
        rate_plans: list[BookingContentPolicyRatePlansItem] | Unset = UNSET
        if _rate_plans is not UNSET:
            rate_plans = []
            for rate_plans_item_data in _rate_plans:
                rate_plans_item = BookingContentPolicyRatePlansItem.from_dict(rate_plans_item_data)



                rate_plans.append(rate_plans_item)


        booking_content_policy = cls(
            id=id,
            policy_code=policy_code,
            description=description,
            prepayment_required=prepayment_required,
            is_default=is_default,
            name=name,
            prepayment_description=prepayment_description,
            non_refundable=non_refundable,
            rate_plans=rate_plans,
        )


        booking_content_policy.additional_properties = d
        return booking_content_policy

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
