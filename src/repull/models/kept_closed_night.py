from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.kept_closed_night_reason import KeptClosedNightReason
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.kept_closed_night_reservation_type_0 import KeptClosedNightReservationType0





T = TypeVar("T", bound="KeptClosedNight")



@_attrs_define
class KeptClosedNight:
    """ A night a write asked to open that stays closed. `reservation_holds_night`: Repull's calendar keeps it closed
    because a reservation holds it — opening it could let a second guest book the same night. To release a booked night,
    cancel the reservation: `POST /v1/reservations/{id}/cancel` (with `scope: "repull"` for a channel booking).
    `airbnb_exclusive`: the night opened in Repull's calendar and on Airbnb, but it is held for Airbnb by Optimize for
    Airbnb, so it was sent closed to `channel` until the booking period ends (https://repull.dev/docs/channels/airbnb-
    optimize). `channel_close_out`: the night opened, but `channel` keeps it closed by a close-out set for that channel.

        Attributes:
            listing_id (str): The listing (property) the night belongs to.
            date (datetime.date):
            reason (KeptClosedNightReason): `reservation_holds_night`: a reservation sits on this night (its check-out day
                is not held). `airbnb_exclusive`: held for Airbnb by Optimize for Airbnb, so closed on `channel`.
                `channel_close_out`: closed on `channel` by a close-out for that channel.
            reservation (KeptClosedNightReservationType0 | None): The reservation holding the night.
            channel (str | Unset): On `airbnb_exclusive` and `channel_close_out`: the channel the night was sent closed to.
                Absent on `reservation_holds_night` (closed everywhere). Example: booking.
     """

    listing_id: str
    date: datetime.date
    reason: KeptClosedNightReason
    reservation: KeptClosedNightReservationType0 | None
    channel: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.kept_closed_night_reservation_type_0 import KeptClosedNightReservationType0
        listing_id = self.listing_id

        date = self.date.isoformat()

        reason = self.reason.value

        reservation: dict[str, Any] | None
        if isinstance(self.reservation, KeptClosedNightReservationType0):
            reservation = self.reservation.to_dict()
        else:
            reservation = self.reservation

        channel = self.channel


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "listingId": listing_id,
            "date": date,
            "reason": reason,
            "reservation": reservation,
        })
        if channel is not UNSET:
            field_dict["channel"] = channel

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.kept_closed_night_reservation_type_0 import KeptClosedNightReservationType0
        d = dict(src_dict)
        listing_id = d.pop("listingId")

        date = isoparse(d.pop("date")).date()




        reason = KeptClosedNightReason(d.pop("reason"))




        def _parse_reservation(data: object) -> KeptClosedNightReservationType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reservation_type_0 = KeptClosedNightReservationType0.from_dict(data)



                return reservation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(KeptClosedNightReservationType0 | None, data)

        reservation = _parse_reservation(d.pop("reservation"))


        channel = d.pop("channel", UNSET)

        kept_closed_night = cls(
            listing_id=listing_id,
            date=date,
            reason=reason,
            reservation=reservation,
            channel=channel,
        )


        kept_closed_night.additional_properties = d
        return kept_closed_night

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
