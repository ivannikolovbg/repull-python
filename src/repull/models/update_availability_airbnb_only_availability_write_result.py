from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_availability_airbnb_only_availability_write_result_pricing_model_set import UpdateAvailabilityAirbnbOnlyAvailabilityWriteResultPricingModelSet
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.kept_closed_night import KeptClosedNight





T = TypeVar("T", bound="UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult")



@_attrs_define
class UpdateAvailabilityAirbnbOnlyAvailabilityWriteResult:
    """ With `channels: ["airbnb"]`: Airbnb's answer, plus the nights Repull's calendar kept closed.

        Attributes:
            success (bool | Unset):
            kept_closed (list[KeptClosedNight] | Unset):
            pricing_model_set (UpdateAvailabilityAirbnbOnlyAvailabilityWriteResultPricingModelSet | Unset): Present only
                when Airbnb refused the write because the listing had no pricing model, and Repull set this model (Full access
                only) and applied the write.
            warning (str | Unset):
     """

    success: bool | Unset = UNSET
    kept_closed: list[KeptClosedNight] | Unset = UNSET
    pricing_model_set: UpdateAvailabilityAirbnbOnlyAvailabilityWriteResultPricingModelSet | Unset = UNSET
    warning: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.kept_closed_night import KeptClosedNight
        success = self.success

        kept_closed: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.kept_closed, Unset):
            kept_closed = []
            for kept_closed_item_data in self.kept_closed:
                kept_closed_item = kept_closed_item_data.to_dict()
                kept_closed.append(kept_closed_item)



        pricing_model_set: str | Unset = UNSET
        if not isinstance(self.pricing_model_set, Unset):
            pricing_model_set = self.pricing_model_set.value


        warning = self.warning


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if success is not UNSET:
            field_dict["success"] = success
        if kept_closed is not UNSET:
            field_dict["keptClosed"] = kept_closed
        if pricing_model_set is not UNSET:
            field_dict["pricingModelSet"] = pricing_model_set
        if warning is not UNSET:
            field_dict["warning"] = warning

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kept_closed_night import KeptClosedNight
        d = dict(src_dict)
        success = d.pop("success", UNSET)

        _kept_closed = d.pop("keptClosed", UNSET)
        kept_closed: list[KeptClosedNight] | Unset = UNSET
        if _kept_closed is not UNSET:
            kept_closed = []
            for kept_closed_item_data in _kept_closed:
                kept_closed_item = KeptClosedNight.from_dict(kept_closed_item_data)



                kept_closed.append(kept_closed_item)


        _pricing_model_set = d.pop("pricingModelSet", UNSET)
        pricing_model_set: UpdateAvailabilityAirbnbOnlyAvailabilityWriteResultPricingModelSet | Unset
        if isinstance(_pricing_model_set,  Unset):
            pricing_model_set = UNSET
        else:
            pricing_model_set = UpdateAvailabilityAirbnbOnlyAvailabilityWriteResultPricingModelSet(_pricing_model_set)




        warning = d.pop("warning", UNSET)

        update_availability_airbnb_only_availability_write_result = cls(
            success=success,
            kept_closed=kept_closed,
            pricing_model_set=pricing_model_set,
            warning=warning,
        )


        update_availability_airbnb_only_availability_write_result.additional_properties = d
        return update_availability_airbnb_only_availability_write_result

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
