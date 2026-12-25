from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.conversation_platform import ConversationPlatform
from ..models.conversation_status import ConversationStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.airbnb_access import AirbnbAccess
  from ..models.conversation_capabilities import ConversationCapabilities
  from ..models.conversation_guest import ConversationGuest
  from ..models.conversation_host import ConversationHost
  from ..models.import_notice import ImportNotice
  from ..models.record_account_type_0 import RecordAccountType0





T = TypeVar("T", bound="GetConversationResponse200")



@_attrs_define
class GetConversationResponse200:
    """ 
        Attributes:
            account (None | RecordAccountType0 | Unset): The connected account a record belongs to — keyed exactly like the
                webhook `account` block and `connect.session.completed`, so one `provider:externalAccountId` key routes reads
                and events to the same user. `null` when it cannot be resolved (never guessed). Until 2027-02-12 the `?account=`
                filter and connection handles also accept the old Extranet / Vrbo login ids (e.g. `booking_extranet:88`); they
                are never sent.
            airbnb_access (AirbnbAccess | None | Unset): Airbnb conversations, on `GET /v1/conversations/{id}`: every
                account on the listing (owner and co-hosts) with its state, and `defaultAccount` — the one a send uses when
                `account` is not given. Pass any connected one as `account` on `POST /v1/conversations/{id}/messages` to send as
                it.
            id (str | Unset):
            platform (ConversationPlatform | Unset):  Example: airbnb.
            external_thread_id (None | str | Unset): The source channel's own thread id (Airbnb thread id, Booking
                conversation id, …). Pass this as the `{threadId}` path param on `POST
                /v1/channels/airbnb/messaging/{threadId}/messages` to reply — it is the bridge from a unified conversation
                straight to the provider-specific send call. `null` when the thread has no external id yet (e.g. a website/email
                thread).
            guest_id (None | str | Unset):
            listing_id (None | str | Unset):
            reservation_id (None | str | Unset):
            subject (None | str | Unset): Thread subject (email/website channels) or null when not applicable.
            last_message_at (datetime.datetime | None | Unset): The conversation's newest activity: the time of its newest
                message (after an import, the newest imported message's own time, not the import time), or of a later change to
                the conversation. `GET /v1/conversations` sorts on it by default.
            last_message_preview (None | str | Unset): Short preview of the most recent message body for list-UI rendering.
            unread_count (int | Unset):
            status (ConversationStatus | Unset): `archived` is reserved for a future bit on `message_threads` — currently
                always `open`.
            created_at (datetime.datetime | Unset):
            updated_at (datetime.datetime | Unset): When the conversation record last changed; the watermark for
                `updated_since`.
            host (ConversationHost | None | Unset):
            guest (ConversationGuest | None | Unset):
            capabilities (ConversationCapabilities | Unset): What the inquiry actions can do on this conversation right now
                — one set of endpoints for every channel, so an app shows the right actions instead of learning from a `422`.
                All `false` / `null` when nothing applies (a booked or closed inquiry, Booking.com, direct, an Airbnb inquiry
                relayed by a PMS). These are the inquiry actions only: replying works on every conversation that takes messages,
                Booking.com included, and a Booking.com booking request is answered on its reservation with `POST
                /v1/reservations/{id}/accept` / `/decline` — Booking.com has no pre-approvals or special offers. Example:
                {'canPreApprove': False, 'canWithdraw': True, 'canSendOffer': True, 'offerPrice': 'breakdown',
                'canPreviewOffer': True}.
            import_notice (ImportNotice | Unset): Added to the body of every data read (reservations, conversations and
                messages, listings and properties, calendar, transactions and payouts, reviews, guests, inquiries, summaries —
                unified and per channel) while an import of a connected account in scope is still running: the first import
                after connecting, a room mapping or a reconnect. Lists, totals and counts in that response are not final — an
                item not imported yet is missing, not absent. A per-channel read is in scope of that channel's imports, and
                `?account_id=` narrows it to that account. The same response's `dataFreshness` says `reason: "importing"`. It
                disappears once the import completes (the `account.import.completed` webhook) or fails. Tell the user the import
                is still running; never present missing items as empty or totals as final.
     """

    account: None | RecordAccountType0 | Unset = UNSET
    airbnb_access: AirbnbAccess | None | Unset = UNSET
    id: str | Unset = UNSET
    platform: ConversationPlatform | Unset = UNSET
    external_thread_id: None | str | Unset = UNSET
    guest_id: None | str | Unset = UNSET
    listing_id: None | str | Unset = UNSET
    reservation_id: None | str | Unset = UNSET
    subject: None | str | Unset = UNSET
    last_message_at: datetime.datetime | None | Unset = UNSET
    last_message_preview: None | str | Unset = UNSET
    unread_count: int | Unset = UNSET
    status: ConversationStatus | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    host: ConversationHost | None | Unset = UNSET
    guest: ConversationGuest | None | Unset = UNSET
    capabilities: ConversationCapabilities | Unset = UNSET
    import_notice: ImportNotice | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.airbnb_access import AirbnbAccess
        from ..models.conversation_capabilities import ConversationCapabilities
        from ..models.conversation_guest import ConversationGuest
        from ..models.conversation_host import ConversationHost
        from ..models.import_notice import ImportNotice
        from ..models.record_account_type_0 import RecordAccountType0
        account: dict[str, Any] | None | Unset
        if isinstance(self.account, Unset):
            account = UNSET
        elif isinstance(self.account, RecordAccountType0):
            account = self.account.to_dict()
        else:
            account = self.account

        airbnb_access: dict[str, Any] | None | Unset
        if isinstance(self.airbnb_access, Unset):
            airbnb_access = UNSET
        elif isinstance(self.airbnb_access, AirbnbAccess):
            airbnb_access = self.airbnb_access.to_dict()
        else:
            airbnb_access = self.airbnb_access

        id = self.id

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.value


        external_thread_id: None | str | Unset
        if isinstance(self.external_thread_id, Unset):
            external_thread_id = UNSET
        else:
            external_thread_id = self.external_thread_id

        guest_id: None | str | Unset
        if isinstance(self.guest_id, Unset):
            guest_id = UNSET
        else:
            guest_id = self.guest_id

        listing_id: None | str | Unset
        if isinstance(self.listing_id, Unset):
            listing_id = UNSET
        else:
            listing_id = self.listing_id

        reservation_id: None | str | Unset
        if isinstance(self.reservation_id, Unset):
            reservation_id = UNSET
        else:
            reservation_id = self.reservation_id

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        last_message_at: None | str | Unset
        if isinstance(self.last_message_at, Unset):
            last_message_at = UNSET
        elif isinstance(self.last_message_at, datetime.datetime):
            last_message_at = self.last_message_at.isoformat()
        else:
            last_message_at = self.last_message_at

        last_message_preview: None | str | Unset
        if isinstance(self.last_message_preview, Unset):
            last_message_preview = UNSET
        else:
            last_message_preview = self.last_message_preview

        unread_count = self.unread_count

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        host: dict[str, Any] | None | Unset
        if isinstance(self.host, Unset):
            host = UNSET
        elif isinstance(self.host, ConversationHost):
            host = self.host.to_dict()
        else:
            host = self.host

        guest: dict[str, Any] | None | Unset
        if isinstance(self.guest, Unset):
            guest = UNSET
        elif isinstance(self.guest, ConversationGuest):
            guest = self.guest.to_dict()
        else:
            guest = self.guest

        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        import_notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.import_notice, Unset):
            import_notice = self.import_notice.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if account is not UNSET:
            field_dict["account"] = account
        if airbnb_access is not UNSET:
            field_dict["airbnbAccess"] = airbnb_access
        if id is not UNSET:
            field_dict["id"] = id
        if platform is not UNSET:
            field_dict["platform"] = platform
        if external_thread_id is not UNSET:
            field_dict["externalThreadId"] = external_thread_id
        if guest_id is not UNSET:
            field_dict["guestId"] = guest_id
        if listing_id is not UNSET:
            field_dict["listingId"] = listing_id
        if reservation_id is not UNSET:
            field_dict["reservationId"] = reservation_id
        if subject is not UNSET:
            field_dict["subject"] = subject
        if last_message_at is not UNSET:
            field_dict["lastMessageAt"] = last_message_at
        if last_message_preview is not UNSET:
            field_dict["lastMessagePreview"] = last_message_preview
        if unread_count is not UNSET:
            field_dict["unreadCount"] = unread_count
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if host is not UNSET:
            field_dict["host"] = host
        if guest is not UNSET:
            field_dict["guest"] = guest
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if import_notice is not UNSET:
            field_dict["importNotice"] = import_notice

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airbnb_access import AirbnbAccess
        from ..models.conversation_capabilities import ConversationCapabilities
        from ..models.conversation_guest import ConversationGuest
        from ..models.conversation_host import ConversationHost
        from ..models.import_notice import ImportNotice
        from ..models.record_account_type_0 import RecordAccountType0
        d = dict(src_dict)
        def _parse_account(data: object) -> None | RecordAccountType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_record_account_type_0 = RecordAccountType0.from_dict(data)



                return componentsschemas_record_account_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecordAccountType0 | Unset, data)

        account = _parse_account(d.pop("account", UNSET))


        def _parse_airbnb_access(data: object) -> AirbnbAccess | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                airbnb_access_type_1 = AirbnbAccess.from_dict(data)



                return airbnb_access_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AirbnbAccess | None | Unset, data)

        airbnb_access = _parse_airbnb_access(d.pop("airbnbAccess", UNSET))


        id = d.pop("id", UNSET)

        _platform = d.pop("platform", UNSET)
        platform: ConversationPlatform | Unset
        if isinstance(_platform,  Unset):
            platform = UNSET
        else:
            platform = ConversationPlatform(_platform)




        def _parse_external_thread_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_thread_id = _parse_external_thread_id(d.pop("externalThreadId", UNSET))


        def _parse_guest_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        guest_id = _parse_guest_id(d.pop("guestId", UNSET))


        def _parse_listing_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        listing_id = _parse_listing_id(d.pop("listingId", UNSET))


        def _parse_reservation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reservation_id = _parse_reservation_id(d.pop("reservationId", UNSET))


        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("subject", UNSET))


        def _parse_last_message_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_message_at_type_0 = isoparse(data)



                return last_message_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_message_at = _parse_last_message_at(d.pop("lastMessageAt", UNSET))


        def _parse_last_message_preview(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_message_preview = _parse_last_message_preview(d.pop("lastMessagePreview", UNSET))


        unread_count = d.pop("unreadCount", UNSET)

        _status = d.pop("status", UNSET)
        status: ConversationStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = ConversationStatus(_status)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)




        def _parse_host(data: object) -> ConversationHost | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                host_type_1 = ConversationHost.from_dict(data)



                return host_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConversationHost | None | Unset, data)

        host = _parse_host(d.pop("host", UNSET))


        def _parse_guest(data: object) -> ConversationGuest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                guest_type_1 = ConversationGuest.from_dict(data)



                return guest_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConversationGuest | None | Unset, data)

        guest = _parse_guest(d.pop("guest", UNSET))


        _capabilities = d.pop("capabilities", UNSET)
        capabilities: ConversationCapabilities | Unset
        if isinstance(_capabilities,  Unset):
            capabilities = UNSET
        else:
            capabilities = ConversationCapabilities.from_dict(_capabilities)




        _import_notice = d.pop("importNotice", UNSET)
        import_notice: ImportNotice | Unset
        if isinstance(_import_notice,  Unset):
            import_notice = UNSET
        else:
            import_notice = ImportNotice.from_dict(_import_notice)




        get_conversation_response_200 = cls(
            account=account,
            airbnb_access=airbnb_access,
            id=id,
            platform=platform,
            external_thread_id=external_thread_id,
            guest_id=guest_id,
            listing_id=listing_id,
            reservation_id=reservation_id,
            subject=subject,
            last_message_at=last_message_at,
            last_message_preview=last_message_preview,
            unread_count=unread_count,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            host=host,
            guest=guest,
            capabilities=capabilities,
            import_notice=import_notice,
        )


        get_conversation_response_200.additional_properties = d
        return get_conversation_response_200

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
