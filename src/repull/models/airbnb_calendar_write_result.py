from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.kept_closed_night import KeptClosedNight





T = TypeVar("T", bound="AirbnbCalendarWriteResult")



@_attrs_define
class AirbnbCalendarWriteResult:
    """ Answer to a `type: "calendar"` write. Other `type`s answer with what Airbnb returned for that sub-resource.

        Attributes:
            success (bool | Unset):
            kept_closed (list[KeptClosedNight] | Unset): Nights an `availability: "available"` operation asked to open that
                a reservation (from any channel) holds. Airbnb took the open, but Repull's calendar keeps these nights closed,
                so the next calendar push from Repull closes them on Airbnb again. The rest of the operation (price, stay rules)
                was applied. Empty when nothing was kept closed.
            warning (str | Unset): Present only when a night was kept closed.
     """

    success: bool | Unset = UNSET
    kept_closed: list[KeptClosedNight] | Unset = UNSET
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



        warning = self.warning


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if success is not UNSET:
            field_dict["success"] = success
        if kept_closed is not UNSET:
            field_dict["keptClosed"] = kept_closed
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


        warning = d.pop("warning", UNSET)

        airbnb_calendar_write_result = cls(
            success=success,
            kept_closed=kept_closed,
            warning=warning,
        )


        airbnb_calendar_write_result.additional_properties = d
        return airbnb_calendar_write_result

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
