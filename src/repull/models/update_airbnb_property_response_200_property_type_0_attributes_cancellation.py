from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_airbnb_property_response_200_property_type_0_attributes_cancellation_short_stay_policy_type_1 import UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType1
from ..models.update_airbnb_property_response_200_property_type_0_attributes_cancellation_short_stay_policy_type_2_type_1 import UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType2Type1
from ..models.update_airbnb_property_response_200_property_type_0_attributes_cancellation_short_stay_policy_type_3_type_1 import UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType3Type1
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.update_airbnb_property_response_200_property_type_0_attributes_cancellation_non_refundable import UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationNonRefundable





T = TypeVar("T", bound="UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellation")



@_attrs_define
class UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellation:
    """ 
        Attributes:
            short_stay_policy (None | Unset |
                UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType1 |
                UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType2Type1 |
                UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType3Type1): `limited` is
                CANCEL_FIRM_14 (Airbnb's Limited), `firm` CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD (Airbnb's Firm).
            short_stay_policy_id (None | str | Unset): Airbnb's own id, e.g. `CANCEL_FIRM_14` (Limited).
            long_stay_policy (None | str | Unset):  Example: CANCEL_LONG_TERM_FAIR.
            non_refundable (UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationNonRefundable | Unset):
            eligible_short_stay_policies (list[str] | Unset): The short-stay policies this property may use.
            eligible_long_stay_policies (list[str] | Unset):
     """

    short_stay_policy: None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType2Type1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType3Type1 = UNSET
    short_stay_policy_id: None | str | Unset = UNSET
    long_stay_policy: None | str | Unset = UNSET
    non_refundable: UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationNonRefundable | Unset = UNSET
    eligible_short_stay_policies: list[str] | Unset = UNSET
    eligible_long_stay_policies: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_cancellation_non_refundable import UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationNonRefundable
        short_stay_policy: None | str | Unset
        if isinstance(self.short_stay_policy, Unset):
            short_stay_policy = UNSET
        elif isinstance(self.short_stay_policy, UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType1):
            short_stay_policy = self.short_stay_policy.value
        elif isinstance(self.short_stay_policy, UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType2Type1):
            short_stay_policy = self.short_stay_policy.value
        elif isinstance(self.short_stay_policy, UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType3Type1):
            short_stay_policy = self.short_stay_policy.value
        else:
            short_stay_policy = self.short_stay_policy

        short_stay_policy_id: None | str | Unset
        if isinstance(self.short_stay_policy_id, Unset):
            short_stay_policy_id = UNSET
        else:
            short_stay_policy_id = self.short_stay_policy_id

        long_stay_policy: None | str | Unset
        if isinstance(self.long_stay_policy, Unset):
            long_stay_policy = UNSET
        else:
            long_stay_policy = self.long_stay_policy

        non_refundable: dict[str, Any] | Unset = UNSET
        if not isinstance(self.non_refundable, Unset):
            non_refundable = self.non_refundable.to_dict()

        eligible_short_stay_policies: list[str] | Unset = UNSET
        if not isinstance(self.eligible_short_stay_policies, Unset):
            eligible_short_stay_policies = self.eligible_short_stay_policies



        eligible_long_stay_policies: list[str] | Unset = UNSET
        if not isinstance(self.eligible_long_stay_policies, Unset):
            eligible_long_stay_policies = self.eligible_long_stay_policies




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if short_stay_policy is not UNSET:
            field_dict["shortStayPolicy"] = short_stay_policy
        if short_stay_policy_id is not UNSET:
            field_dict["shortStayPolicyId"] = short_stay_policy_id
        if long_stay_policy is not UNSET:
            field_dict["longStayPolicy"] = long_stay_policy
        if non_refundable is not UNSET:
            field_dict["nonRefundable"] = non_refundable
        if eligible_short_stay_policies is not UNSET:
            field_dict["eligibleShortStayPolicies"] = eligible_short_stay_policies
        if eligible_long_stay_policies is not UNSET:
            field_dict["eligibleLongStayPolicies"] = eligible_long_stay_policies

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_airbnb_property_response_200_property_type_0_attributes_cancellation_non_refundable import UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationNonRefundable
        d = dict(src_dict)
        def _parse_short_stay_policy(data: object) -> None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType2Type1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType3Type1:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                short_stay_policy_type_1 = UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType1(data)



                return short_stay_policy_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                short_stay_policy_type_2_type_1 = UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType2Type1(data)



                return short_stay_policy_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                short_stay_policy_type_3_type_1 = UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType3Type1(data)



                return short_stay_policy_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType2Type1 | UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType3Type1, data)

        short_stay_policy = _parse_short_stay_policy(d.pop("shortStayPolicy", UNSET))


        def _parse_short_stay_policy_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        short_stay_policy_id = _parse_short_stay_policy_id(d.pop("shortStayPolicyId", UNSET))


        def _parse_long_stay_policy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        long_stay_policy = _parse_long_stay_policy(d.pop("longStayPolicy", UNSET))


        _non_refundable = d.pop("nonRefundable", UNSET)
        non_refundable: UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationNonRefundable | Unset
        if isinstance(_non_refundable,  Unset):
            non_refundable = UNSET
        else:
            non_refundable = UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationNonRefundable.from_dict(_non_refundable)




        eligible_short_stay_policies = cast(list[str], d.pop("eligibleShortStayPolicies", UNSET))


        eligible_long_stay_policies = cast(list[str], d.pop("eligibleLongStayPolicies", UNSET))


        update_airbnb_property_response_200_property_type_0_attributes_cancellation = cls(
            short_stay_policy=short_stay_policy,
            short_stay_policy_id=short_stay_policy_id,
            long_stay_policy=long_stay_policy,
            non_refundable=non_refundable,
            eligible_short_stay_policies=eligible_short_stay_policies,
            eligible_long_stay_policies=eligible_long_stay_policies,
        )


        update_airbnb_property_response_200_property_type_0_attributes_cancellation.additional_properties = d
        return update_airbnb_property_response_200_property_type_0_attributes_cancellation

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
