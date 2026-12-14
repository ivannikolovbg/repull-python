from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.reservation_action_capabilities_windows_can_change_stay_type_0 import ReservationActionCapabilitiesWindowsCanChangeStayType0
  from ..models.reservation_action_capabilities_windows_can_report_invalid_card_type_0 import ReservationActionCapabilitiesWindowsCanReportInvalidCardType0
  from ..models.reservation_action_capabilities_windows_can_report_misconduct_type_0 import ReservationActionCapabilitiesWindowsCanReportMisconductType0
  from ..models.reservation_action_capabilities_windows_can_report_no_show_type_0 import ReservationActionCapabilitiesWindowsCanReportNoShowType0





T = TypeVar("T", bound="ReservationActionCapabilitiesWindows")



@_attrs_define
class ReservationActionCapabilitiesWindows:
    """ The channel's window for each window-bound action, under the flag's name.

        Attributes:
            can_report_no_show (None | ReservationActionCapabilitiesWindowsCanReportNoShowType0): The channel's time window
                for this action on this booking (ISO 8601, UTC; worked out in the property's time zone). `until: null` = no end
                we know of. `null` when the channel has no such action for this booking.
            can_report_invalid_card (None | ReservationActionCapabilitiesWindowsCanReportInvalidCardType0): The channel's
                time window for this action on this booking (ISO 8601, UTC; worked out in the property's time zone). `until:
                null` = no end we know of. `null` when the channel has no such action for this booking.
            can_change_stay (None | ReservationActionCapabilitiesWindowsCanChangeStayType0): The channel's time window for
                this action on this booking (ISO 8601, UTC; worked out in the property's time zone). `until: null` = no end we
                know of. `null` when the channel has no such action for this booking.
            can_report_misconduct (None | ReservationActionCapabilitiesWindowsCanReportMisconductType0): The channel's time
                window for this action on this booking (ISO 8601, UTC; worked out in the property's time zone). `until: null` =
                no end we know of. `null` when the channel has no such action for this booking.
     """

    can_report_no_show: None | ReservationActionCapabilitiesWindowsCanReportNoShowType0
    can_report_invalid_card: None | ReservationActionCapabilitiesWindowsCanReportInvalidCardType0
    can_change_stay: None | ReservationActionCapabilitiesWindowsCanChangeStayType0
    can_report_misconduct: None | ReservationActionCapabilitiesWindowsCanReportMisconductType0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.reservation_action_capabilities_windows_can_change_stay_type_0 import ReservationActionCapabilitiesWindowsCanChangeStayType0
        from ..models.reservation_action_capabilities_windows_can_report_invalid_card_type_0 import ReservationActionCapabilitiesWindowsCanReportInvalidCardType0
        from ..models.reservation_action_capabilities_windows_can_report_misconduct_type_0 import ReservationActionCapabilitiesWindowsCanReportMisconductType0
        from ..models.reservation_action_capabilities_windows_can_report_no_show_type_0 import ReservationActionCapabilitiesWindowsCanReportNoShowType0
        can_report_no_show: dict[str, Any] | None
        if isinstance(self.can_report_no_show, ReservationActionCapabilitiesWindowsCanReportNoShowType0):
            can_report_no_show = self.can_report_no_show.to_dict()
        else:
            can_report_no_show = self.can_report_no_show

        can_report_invalid_card: dict[str, Any] | None
        if isinstance(self.can_report_invalid_card, ReservationActionCapabilitiesWindowsCanReportInvalidCardType0):
            can_report_invalid_card = self.can_report_invalid_card.to_dict()
        else:
            can_report_invalid_card = self.can_report_invalid_card

        can_change_stay: dict[str, Any] | None
        if isinstance(self.can_change_stay, ReservationActionCapabilitiesWindowsCanChangeStayType0):
            can_change_stay = self.can_change_stay.to_dict()
        else:
            can_change_stay = self.can_change_stay

        can_report_misconduct: dict[str, Any] | None
        if isinstance(self.can_report_misconduct, ReservationActionCapabilitiesWindowsCanReportMisconductType0):
            can_report_misconduct = self.can_report_misconduct.to_dict()
        else:
            can_report_misconduct = self.can_report_misconduct


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "canReportNoShow": can_report_no_show,
            "canReportInvalidCard": can_report_invalid_card,
            "canChangeStay": can_change_stay,
            "canReportMisconduct": can_report_misconduct,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reservation_action_capabilities_windows_can_change_stay_type_0 import ReservationActionCapabilitiesWindowsCanChangeStayType0
        from ..models.reservation_action_capabilities_windows_can_report_invalid_card_type_0 import ReservationActionCapabilitiesWindowsCanReportInvalidCardType0
        from ..models.reservation_action_capabilities_windows_can_report_misconduct_type_0 import ReservationActionCapabilitiesWindowsCanReportMisconductType0
        from ..models.reservation_action_capabilities_windows_can_report_no_show_type_0 import ReservationActionCapabilitiesWindowsCanReportNoShowType0
        d = dict(src_dict)
        def _parse_can_report_no_show(data: object) -> None | ReservationActionCapabilitiesWindowsCanReportNoShowType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                can_report_no_show_type_0 = ReservationActionCapabilitiesWindowsCanReportNoShowType0.from_dict(data)



                return can_report_no_show_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationActionCapabilitiesWindowsCanReportNoShowType0, data)

        can_report_no_show = _parse_can_report_no_show(d.pop("canReportNoShow"))


        def _parse_can_report_invalid_card(data: object) -> None | ReservationActionCapabilitiesWindowsCanReportInvalidCardType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                can_report_invalid_card_type_0 = ReservationActionCapabilitiesWindowsCanReportInvalidCardType0.from_dict(data)



                return can_report_invalid_card_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationActionCapabilitiesWindowsCanReportInvalidCardType0, data)

        can_report_invalid_card = _parse_can_report_invalid_card(d.pop("canReportInvalidCard"))


        def _parse_can_change_stay(data: object) -> None | ReservationActionCapabilitiesWindowsCanChangeStayType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                can_change_stay_type_0 = ReservationActionCapabilitiesWindowsCanChangeStayType0.from_dict(data)



                return can_change_stay_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationActionCapabilitiesWindowsCanChangeStayType0, data)

        can_change_stay = _parse_can_change_stay(d.pop("canChangeStay"))


        def _parse_can_report_misconduct(data: object) -> None | ReservationActionCapabilitiesWindowsCanReportMisconductType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                can_report_misconduct_type_0 = ReservationActionCapabilitiesWindowsCanReportMisconductType0.from_dict(data)



                return can_report_misconduct_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReservationActionCapabilitiesWindowsCanReportMisconductType0, data)

        can_report_misconduct = _parse_can_report_misconduct(d.pop("canReportMisconduct"))


        reservation_action_capabilities_windows = cls(
            can_report_no_show=can_report_no_show,
            can_report_invalid_card=can_report_invalid_card,
            can_change_stay=can_change_stay,
            can_report_misconduct=can_report_misconduct,
        )


        reservation_action_capabilities_windows.additional_properties = d
        return reservation_action_capabilities_windows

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
