from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.rate_plan_catalog_response_data_channels_item_channel import RatePlanCatalogResponseDataChannelsItemChannel
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rate_plan_catalog_response_data_channels_item_cancellation_policies_item import RatePlanCatalogResponseDataChannelsItemCancellationPoliciesItem
  from ..models.rate_plan_catalog_response_data_channels_item_capabilities import RatePlanCatalogResponseDataChannelsItemCapabilities
  from ..models.rate_plan_catalog_response_data_channels_item_derived import RatePlanCatalogResponseDataChannelsItemDerived
  from ..models.rate_plan_catalog_response_data_channels_item_limits import RatePlanCatalogResponseDataChannelsItemLimits
  from ..models.rate_plan_catalog_response_data_channels_item_meal_plans_item import RatePlanCatalogResponseDataChannelsItemMealPlansItem





T = TypeVar("T", bound="RatePlanCatalogResponseDataChannelsItem")



@_attrs_define
class RatePlanCatalogResponseDataChannelsItem:
    """ 
        Attributes:
            channel (RatePlanCatalogResponseDataChannelsItemChannel | Unset):
            property_id (str | Unset):
            capabilities (RatePlanCatalogResponseDataChannelsItemCapabilities | Unset):
            meal_plans (list[RatePlanCatalogResponseDataChannelsItemMealPlansItem] | Unset):
            cancellation_policies (list[RatePlanCatalogResponseDataChannelsItemCancellationPoliciesItem] | Unset):
            limits (RatePlanCatalogResponseDataChannelsItemLimits | Unset):
            calendar_plan_id (None | str | Unset):
            fields (list[str] | Unset): Expedia: the plan fields a create / update takes.
            derived (RatePlanCatalogResponseDataChannelsItemDerived | Unset): Expedia: how its derived plans work.
            note (str | Unset):
     """

    channel: RatePlanCatalogResponseDataChannelsItemChannel | Unset = UNSET
    property_id: str | Unset = UNSET
    capabilities: RatePlanCatalogResponseDataChannelsItemCapabilities | Unset = UNSET
    meal_plans: list[RatePlanCatalogResponseDataChannelsItemMealPlansItem] | Unset = UNSET
    cancellation_policies: list[RatePlanCatalogResponseDataChannelsItemCancellationPoliciesItem] | Unset = UNSET
    limits: RatePlanCatalogResponseDataChannelsItemLimits | Unset = UNSET
    calendar_plan_id: None | str | Unset = UNSET
    fields: list[str] | Unset = UNSET
    derived: RatePlanCatalogResponseDataChannelsItemDerived | Unset = UNSET
    note: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rate_plan_catalog_response_data_channels_item_cancellation_policies_item import RatePlanCatalogResponseDataChannelsItemCancellationPoliciesItem
        from ..models.rate_plan_catalog_response_data_channels_item_capabilities import RatePlanCatalogResponseDataChannelsItemCapabilities
        from ..models.rate_plan_catalog_response_data_channels_item_derived import RatePlanCatalogResponseDataChannelsItemDerived
        from ..models.rate_plan_catalog_response_data_channels_item_limits import RatePlanCatalogResponseDataChannelsItemLimits
        from ..models.rate_plan_catalog_response_data_channels_item_meal_plans_item import RatePlanCatalogResponseDataChannelsItemMealPlansItem
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        property_id = self.property_id

        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        meal_plans: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.meal_plans, Unset):
            meal_plans = []
            for meal_plans_item_data in self.meal_plans:
                meal_plans_item = meal_plans_item_data.to_dict()
                meal_plans.append(meal_plans_item)



        cancellation_policies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cancellation_policies, Unset):
            cancellation_policies = []
            for cancellation_policies_item_data in self.cancellation_policies:
                cancellation_policies_item = cancellation_policies_item_data.to_dict()
                cancellation_policies.append(cancellation_policies_item)



        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        calendar_plan_id: None | str | Unset
        if isinstance(self.calendar_plan_id, Unset):
            calendar_plan_id = UNSET
        else:
            calendar_plan_id = self.calendar_plan_id

        fields: list[str] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = self.fields



        derived: dict[str, Any] | Unset = UNSET
        if not isinstance(self.derived, Unset):
            derived = self.derived.to_dict()

        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if property_id is not UNSET:
            field_dict["propertyId"] = property_id
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if meal_plans is not UNSET:
            field_dict["mealPlans"] = meal_plans
        if cancellation_policies is not UNSET:
            field_dict["cancellationPolicies"] = cancellation_policies
        if limits is not UNSET:
            field_dict["limits"] = limits
        if calendar_plan_id is not UNSET:
            field_dict["calendarPlanId"] = calendar_plan_id
        if fields is not UNSET:
            field_dict["fields"] = fields
        if derived is not UNSET:
            field_dict["derived"] = derived
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rate_plan_catalog_response_data_channels_item_cancellation_policies_item import RatePlanCatalogResponseDataChannelsItemCancellationPoliciesItem
        from ..models.rate_plan_catalog_response_data_channels_item_capabilities import RatePlanCatalogResponseDataChannelsItemCapabilities
        from ..models.rate_plan_catalog_response_data_channels_item_derived import RatePlanCatalogResponseDataChannelsItemDerived
        from ..models.rate_plan_catalog_response_data_channels_item_limits import RatePlanCatalogResponseDataChannelsItemLimits
        from ..models.rate_plan_catalog_response_data_channels_item_meal_plans_item import RatePlanCatalogResponseDataChannelsItemMealPlansItem
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: RatePlanCatalogResponseDataChannelsItemChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = RatePlanCatalogResponseDataChannelsItemChannel(_channel)




        property_id = d.pop("propertyId", UNSET)

        _capabilities = d.pop("capabilities", UNSET)
        capabilities: RatePlanCatalogResponseDataChannelsItemCapabilities | Unset
        if isinstance(_capabilities,  Unset):
            capabilities = UNSET
        else:
            capabilities = RatePlanCatalogResponseDataChannelsItemCapabilities.from_dict(_capabilities)




        _meal_plans = d.pop("mealPlans", UNSET)
        meal_plans: list[RatePlanCatalogResponseDataChannelsItemMealPlansItem] | Unset = UNSET
        if _meal_plans is not UNSET:
            meal_plans = []
            for meal_plans_item_data in _meal_plans:
                meal_plans_item = RatePlanCatalogResponseDataChannelsItemMealPlansItem.from_dict(meal_plans_item_data)



                meal_plans.append(meal_plans_item)


        _cancellation_policies = d.pop("cancellationPolicies", UNSET)
        cancellation_policies: list[RatePlanCatalogResponseDataChannelsItemCancellationPoliciesItem] | Unset = UNSET
        if _cancellation_policies is not UNSET:
            cancellation_policies = []
            for cancellation_policies_item_data in _cancellation_policies:
                cancellation_policies_item = RatePlanCatalogResponseDataChannelsItemCancellationPoliciesItem.from_dict(cancellation_policies_item_data)



                cancellation_policies.append(cancellation_policies_item)


        _limits = d.pop("limits", UNSET)
        limits: RatePlanCatalogResponseDataChannelsItemLimits | Unset
        if isinstance(_limits,  Unset):
            limits = UNSET
        else:
            limits = RatePlanCatalogResponseDataChannelsItemLimits.from_dict(_limits)




        def _parse_calendar_plan_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        calendar_plan_id = _parse_calendar_plan_id(d.pop("calendarPlanId", UNSET))


        fields = cast(list[str], d.pop("fields", UNSET))


        _derived = d.pop("derived", UNSET)
        derived: RatePlanCatalogResponseDataChannelsItemDerived | Unset
        if isinstance(_derived,  Unset):
            derived = UNSET
        else:
            derived = RatePlanCatalogResponseDataChannelsItemDerived.from_dict(_derived)




        note = d.pop("note", UNSET)

        rate_plan_catalog_response_data_channels_item = cls(
            channel=channel,
            property_id=property_id,
            capabilities=capabilities,
            meal_plans=meal_plans,
            cancellation_policies=cancellation_policies,
            limits=limits,
            calendar_plan_id=calendar_plan_id,
            fields=fields,
            derived=derived,
            note=note,
        )


        rate_plan_catalog_response_data_channels_item.additional_properties = d
        return rate_plan_catalog_response_data_channels_item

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
