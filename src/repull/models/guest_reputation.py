from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.guest_reputation_channel import GuestReputationChannel
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.guest_reputation_category_ratings_item import GuestReputationCategoryRatingsItem





T = TypeVar("T", bound="GuestReputation")



@_attrs_define
class GuestReputation:
    """ What the channel says about the guest. `channel` says which fields apply. **Airbnb** (`channel: "airbnb"`): from
    Airbnb's reservation data (`guest_reputation`, `guest_joined_at`, `is_guest_verified`) — `verified`, `reviewScore`,
    `reviewCount`, `categoryRatings`. **Booking.com** (`channel: "booking"`): from the guest's Request to Book
    (`guestInfo`) — `emailVerified`, `phoneVerified`, `completedStays`, `hasNoShow`, `hasPastMisconduct`, `domestic`,
    `stayedWithHostBefore`; Booking.com sends no reviews. `joinedAt` and `observedAt` apply to both. A signal the
    channel did not give is `null`. Never contains the guest's email address or phone number.

        Attributes:
            channel (GuestReputationChannel | Unset):
            verified (bool | None | Unset): Airbnb only: Airbnb's `is_guest_verified`; `null` when Airbnb did not say.
            review_score (float | None | Unset): Airbnb only: average of the category ratings (1–5). `null` when the guest
                has no ratings. Example: 4.9.
            review_count (int | Unset): Airbnb only: reviews the guest received as the primary booker. `0` when Airbnb
                reports none. Example: 7.
            category_ratings (list[GuestReputationCategoryRatingsItem] | Unset): Airbnb only.
            email_verified (bool | None | Unset): Booking.com only: the guest verified their email address with Booking.com.
                Example: True.
            phone_verified (bool | None | Unset): Booking.com only: the guest verified their phone number with Booking.com.
            completed_stays (None | str | Unset): Booking.com only: completed stays on Booking.com, as Booking.com states
                it. `"5+"` means at least five; `null` when Booking.com gives no count. Example: 5+.
            has_no_show (bool | None | Unset): Booking.com only: the guest has a no-show on record.
            has_past_misconduct (bool | None | Unset): Booking.com only: the guest has past misconduct on record.
            domestic (bool | None | Unset): Booking.com only: the guest lives in the property's country. Example: True.
            stayed_with_host_before (bool | None | Unset): Booking.com only: the guest stayed with you before (Booking.com's
                `hasStayWithPartnerBefore`).
            joined_at (None | str | Unset): When the guest joined the channel: year and month on Airbnb (`2021-04`), the
                year on Booking.com (`2018`). Example: 2021-04.
            observed_at (datetime.datetime | None | Unset): When Repull read it from Airbnb; on Booking.com, when
                Booking.com last updated the request.
     """

    channel: GuestReputationChannel | Unset = UNSET
    verified: bool | None | Unset = UNSET
    review_score: float | None | Unset = UNSET
    review_count: int | Unset = UNSET
    category_ratings: list[GuestReputationCategoryRatingsItem] | Unset = UNSET
    email_verified: bool | None | Unset = UNSET
    phone_verified: bool | None | Unset = UNSET
    completed_stays: None | str | Unset = UNSET
    has_no_show: bool | None | Unset = UNSET
    has_past_misconduct: bool | None | Unset = UNSET
    domestic: bool | None | Unset = UNSET
    stayed_with_host_before: bool | None | Unset = UNSET
    joined_at: None | str | Unset = UNSET
    observed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.guest_reputation_category_ratings_item import GuestReputationCategoryRatingsItem
        channel: str | Unset = UNSET
        if not isinstance(self.channel, Unset):
            channel = self.channel.value


        verified: bool | None | Unset
        if isinstance(self.verified, Unset):
            verified = UNSET
        else:
            verified = self.verified

        review_score: float | None | Unset
        if isinstance(self.review_score, Unset):
            review_score = UNSET
        else:
            review_score = self.review_score

        review_count = self.review_count

        category_ratings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.category_ratings, Unset):
            category_ratings = []
            for category_ratings_item_data in self.category_ratings:
                category_ratings_item = category_ratings_item_data.to_dict()
                category_ratings.append(category_ratings_item)



        email_verified: bool | None | Unset
        if isinstance(self.email_verified, Unset):
            email_verified = UNSET
        else:
            email_verified = self.email_verified

        phone_verified: bool | None | Unset
        if isinstance(self.phone_verified, Unset):
            phone_verified = UNSET
        else:
            phone_verified = self.phone_verified

        completed_stays: None | str | Unset
        if isinstance(self.completed_stays, Unset):
            completed_stays = UNSET
        else:
            completed_stays = self.completed_stays

        has_no_show: bool | None | Unset
        if isinstance(self.has_no_show, Unset):
            has_no_show = UNSET
        else:
            has_no_show = self.has_no_show

        has_past_misconduct: bool | None | Unset
        if isinstance(self.has_past_misconduct, Unset):
            has_past_misconduct = UNSET
        else:
            has_past_misconduct = self.has_past_misconduct

        domestic: bool | None | Unset
        if isinstance(self.domestic, Unset):
            domestic = UNSET
        else:
            domestic = self.domestic

        stayed_with_host_before: bool | None | Unset
        if isinstance(self.stayed_with_host_before, Unset):
            stayed_with_host_before = UNSET
        else:
            stayed_with_host_before = self.stayed_with_host_before

        joined_at: None | str | Unset
        if isinstance(self.joined_at, Unset):
            joined_at = UNSET
        else:
            joined_at = self.joined_at

        observed_at: None | str | Unset
        if isinstance(self.observed_at, Unset):
            observed_at = UNSET
        elif isinstance(self.observed_at, datetime.datetime):
            observed_at = self.observed_at.isoformat()
        else:
            observed_at = self.observed_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if verified is not UNSET:
            field_dict["verified"] = verified
        if review_score is not UNSET:
            field_dict["reviewScore"] = review_score
        if review_count is not UNSET:
            field_dict["reviewCount"] = review_count
        if category_ratings is not UNSET:
            field_dict["categoryRatings"] = category_ratings
        if email_verified is not UNSET:
            field_dict["emailVerified"] = email_verified
        if phone_verified is not UNSET:
            field_dict["phoneVerified"] = phone_verified
        if completed_stays is not UNSET:
            field_dict["completedStays"] = completed_stays
        if has_no_show is not UNSET:
            field_dict["hasNoShow"] = has_no_show
        if has_past_misconduct is not UNSET:
            field_dict["hasPastMisconduct"] = has_past_misconduct
        if domestic is not UNSET:
            field_dict["domestic"] = domestic
        if stayed_with_host_before is not UNSET:
            field_dict["stayedWithHostBefore"] = stayed_with_host_before
        if joined_at is not UNSET:
            field_dict["joinedAt"] = joined_at
        if observed_at is not UNSET:
            field_dict["observedAt"] = observed_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.guest_reputation_category_ratings_item import GuestReputationCategoryRatingsItem
        d = dict(src_dict)
        _channel = d.pop("channel", UNSET)
        channel: GuestReputationChannel | Unset
        if isinstance(_channel,  Unset):
            channel = UNSET
        else:
            channel = GuestReputationChannel(_channel)




        def _parse_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        verified = _parse_verified(d.pop("verified", UNSET))


        def _parse_review_score(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        review_score = _parse_review_score(d.pop("reviewScore", UNSET))


        review_count = d.pop("reviewCount", UNSET)

        _category_ratings = d.pop("categoryRatings", UNSET)
        category_ratings: list[GuestReputationCategoryRatingsItem] | Unset = UNSET
        if _category_ratings is not UNSET:
            category_ratings = []
            for category_ratings_item_data in _category_ratings:
                category_ratings_item = GuestReputationCategoryRatingsItem.from_dict(category_ratings_item_data)



                category_ratings.append(category_ratings_item)


        def _parse_email_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        email_verified = _parse_email_verified(d.pop("emailVerified", UNSET))


        def _parse_phone_verified(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        phone_verified = _parse_phone_verified(d.pop("phoneVerified", UNSET))


        def _parse_completed_stays(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        completed_stays = _parse_completed_stays(d.pop("completedStays", UNSET))


        def _parse_has_no_show(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_no_show = _parse_has_no_show(d.pop("hasNoShow", UNSET))


        def _parse_has_past_misconduct(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_past_misconduct = _parse_has_past_misconduct(d.pop("hasPastMisconduct", UNSET))


        def _parse_domestic(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        domestic = _parse_domestic(d.pop("domestic", UNSET))


        def _parse_stayed_with_host_before(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        stayed_with_host_before = _parse_stayed_with_host_before(d.pop("stayedWithHostBefore", UNSET))


        def _parse_joined_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        joined_at = _parse_joined_at(d.pop("joinedAt", UNSET))


        def _parse_observed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                observed_at_type_0 = isoparse(data)



                return observed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        observed_at = _parse_observed_at(d.pop("observedAt", UNSET))


        guest_reputation = cls(
            channel=channel,
            verified=verified,
            review_score=review_score,
            review_count=review_count,
            category_ratings=category_ratings,
            email_verified=email_verified,
            phone_verified=phone_verified,
            completed_stays=completed_stays,
            has_no_show=has_no_show,
            has_past_misconduct=has_past_misconduct,
            domestic=domestic,
            stayed_with_host_before=stayed_with_host_before,
            joined_at=joined_at,
            observed_at=observed_at,
        )


        guest_reputation.additional_properties = d
        return guest_reputation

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
