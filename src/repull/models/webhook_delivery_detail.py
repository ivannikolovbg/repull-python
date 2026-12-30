from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_event_type import WebhookEventType
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.account_calendar_access_changed_event import AccountCalendarAccessChangedEvent
  from ..models.account_card_vault_resumed_event import AccountCardVaultResumedEvent
  from ..models.account_card_vault_suspended_event import AccountCardVaultSuspendedEvent
  from ..models.account_created_event import AccountCreatedEvent
  from ..models.account_disconnected_event import AccountDisconnectedEvent
  from ..models.account_import_completed_event import AccountImportCompletedEvent
  from ..models.account_import_failed_event import AccountImportFailedEvent
  from ..models.account_import_started_event import AccountImportStartedEvent
  from ..models.account_notifications_missing_event import AccountNotificationsMissingEvent
  from ..models.account_units_added_event import AccountUnitsAddedEvent
  from ..models.ai_operation_completed_event import AiOperationCompletedEvent
  from ..models.ai_operation_failed_event import AiOperationFailedEvent
  from ..models.airbnb_optimize_opportunities_refreshed_event import AirbnbOptimizeOpportunitiesRefreshedEvent
  from ..models.airbnb_optimize_window_ended_event import AirbnbOptimizeWindowEndedEvent
  from ..models.airbnb_optimize_window_started_event import AirbnbOptimizeWindowStartedEvent
  from ..models.airbnb_seamless_entry_disconnected_event import AirbnbSeamlessEntryDisconnectedEvent
  from ..models.booking_unacknowledged_event import BookingUnacknowledgedEvent
  from ..models.channel_degraded_event import ChannelDegradedEvent
  from ..models.channel_sync_failed_event import ChannelSyncFailedEvent
  from ..models.connect_session_abandoned_event import ConnectSessionAbandonedEvent
  from ..models.connect_session_completed_event import ConnectSessionCompletedEvent
  from ..models.conversation_message_status_changed_event import ConversationMessageStatusChangedEvent
  from ..models.inquiry_created_event import InquiryCreatedEvent
  from ..models.inquiry_updated_event import InquiryUpdatedEvent
  from ..models.listing_content_review_status_changed_event import ListingContentReviewStatusChangedEvent
  from ..models.listing_contract_status_changed_event import ListingContractStatusChangedEvent
  from ..models.listing_created_event import ListingCreatedEvent
  from ..models.listing_deleted_event import ListingDeletedEvent
  from ..models.listing_ical_feed_changed_event import ListingIcalFeedChangedEvent
  from ..models.listing_reactivated_event import ListingReactivatedEvent
  from ..models.listing_suspended_event import ListingSuspendedEvent
  from ..models.listing_updated_event import ListingUpdatedEvent
  from ..models.migration_completed_event import MigrationCompletedEvent
  from ..models.migration_failed_event import MigrationFailedEvent
  from ..models.payment_completed_event import PaymentCompletedEvent
  from ..models.payment_refunded_event import PaymentRefundedEvent
  from ..models.payout_completed_event import PayoutCompletedEvent
  from ..models.repull_ping_event import RepullPingEvent
  from ..models.reservation_alteration_created_event import ReservationAlterationCreatedEvent
  from ..models.reservation_alteration_responded_event import ReservationAlterationRespondedEvent
  from ..models.reservation_cancelled_event import ReservationCancelledEvent
  from ..models.reservation_card_deleted_event import ReservationCardDeletedEvent
  from ..models.reservation_card_status_changed_event import ReservationCardStatusChangedEvent
  from ..models.reservation_card_tokenized_event import ReservationCardTokenizedEvent
  from ..models.reservation_created_event import ReservationCreatedEvent
  from ..models.reservation_message_reaction_event import ReservationMessageReactionEvent
  from ..models.reservation_message_read_event import ReservationMessageReadEvent
  from ..models.reservation_message_received_event import ReservationMessageReceivedEvent
  from ..models.reservation_message_sent_event import ReservationMessageSentEvent
  from ..models.reservation_message_updated_event import ReservationMessageUpdatedEvent
  from ..models.reservation_request_created_event import ReservationRequestCreatedEvent
  from ..models.reservation_request_updated_event import ReservationRequestUpdatedEvent
  from ..models.reservation_thread_assigned_event import ReservationThreadAssignedEvent
  from ..models.reservation_updated_event import ReservationUpdatedEvent
  from ..models.review_created_event import ReviewCreatedEvent
  from ..models.review_responded_event import ReviewRespondedEvent
  from ..models.usage_quota_warning_event import UsageQuotaWarningEvent
  from ..models.webhook_delivery_detail_request_headers_type_0 import WebhookDeliveryDetailRequestHeadersType0
  from ..models.webhook_delivery_detail_response_headers_type_0 import WebhookDeliveryDetailResponseHeadersType0





T = TypeVar("T", bound="WebhookDeliveryDetail")



@_attrs_define
class WebhookDeliveryDetail:
    """ Full request + response capture for one delivery attempt. `payload` is the exact `WebhookEvent` envelope that was
    (or would have been) POSTed to the subscription URL.

        Attributes:
            id (str | Unset):
            event_id (str | Unset):
            event_type (WebhookEventType | Unset): Canonical event type identifier. Every webhook delivery declares one of
                these in its `type` field; SDKs key the discriminated `WebhookEvent` union on this value.
            payload (AccountCalendarAccessChangedEvent | AccountCardVaultResumedEvent | AccountCardVaultSuspendedEvent |
                AccountCreatedEvent | AccountDisconnectedEvent | AccountImportCompletedEvent | AccountImportFailedEvent |
                AccountImportStartedEvent | AccountNotificationsMissingEvent | AccountUnitsAddedEvent |
                AiOperationCompletedEvent | AiOperationFailedEvent | AirbnbOptimizeOpportunitiesRefreshedEvent |
                AirbnbOptimizeWindowEndedEvent | AirbnbOptimizeWindowStartedEvent | AirbnbSeamlessEntryDisconnectedEvent |
                BookingUnacknowledgedEvent | ChannelDegradedEvent | ChannelSyncFailedEvent | ConnectSessionAbandonedEvent |
                ConnectSessionCompletedEvent | ConversationMessageStatusChangedEvent | InquiryCreatedEvent | InquiryUpdatedEvent
                | ListingContentReviewStatusChangedEvent | ListingContractStatusChangedEvent | ListingCreatedEvent |
                ListingDeletedEvent | ListingIcalFeedChangedEvent | ListingReactivatedEvent | ListingSuspendedEvent |
                ListingUpdatedEvent | MigrationCompletedEvent | MigrationFailedEvent | PaymentCompletedEvent |
                PaymentRefundedEvent | PayoutCompletedEvent | RepullPingEvent | ReservationAlterationCreatedEvent |
                ReservationAlterationRespondedEvent | ReservationCancelledEvent | ReservationCardDeletedEvent |
                ReservationCardStatusChangedEvent | ReservationCardTokenizedEvent | ReservationCreatedEvent |
                ReservationMessageReactionEvent | ReservationMessageReadEvent | ReservationMessageReceivedEvent |
                ReservationMessageSentEvent | ReservationMessageUpdatedEvent | ReservationRequestCreatedEvent |
                ReservationRequestUpdatedEvent | ReservationThreadAssignedEvent | ReservationUpdatedEvent | ReviewCreatedEvent |
                ReviewRespondedEvent | Unset | UsageQuotaWarningEvent): The full event envelope POSTed to your webhook URL.
                Discriminated on `type` — narrow `event.data` by switching on `event.type`. Use the matching `*Event` variant
                directly if your SDK lacks discriminator support. Events about an inactive listing (reservations, messages,
                alterations, reviews, payments, calendar and listing events) are not delivered. The data keeps syncing while the
                listing is inactive, but its events are never sent — including after you reactivate it; webhooks resume for
                events that happen from reactivation on. Account-level events are always delivered.
            request_headers (None | Unset | WebhookDeliveryDetailRequestHeadersType0):
            status_code (int | None | Unset):
            response_headers (None | Unset | WebhookDeliveryDetailResponseHeadersType0):
            response_body (None | str | Unset):
            response_time_ms (int | None | Unset):
            attempt (int | Unset):
            success (bool | Unset):
            error_message (None | str | Unset):
            created_at (datetime.datetime | Unset):
     """

    id: str | Unset = UNSET
    event_id: str | Unset = UNSET
    event_type: WebhookEventType | Unset = UNSET
    payload: AccountCalendarAccessChangedEvent | AccountCardVaultResumedEvent | AccountCardVaultSuspendedEvent | AccountCreatedEvent | AccountDisconnectedEvent | AccountImportCompletedEvent | AccountImportFailedEvent | AccountImportStartedEvent | AccountNotificationsMissingEvent | AccountUnitsAddedEvent | AiOperationCompletedEvent | AiOperationFailedEvent | AirbnbOptimizeOpportunitiesRefreshedEvent | AirbnbOptimizeWindowEndedEvent | AirbnbOptimizeWindowStartedEvent | AirbnbSeamlessEntryDisconnectedEvent | BookingUnacknowledgedEvent | ChannelDegradedEvent | ChannelSyncFailedEvent | ConnectSessionAbandonedEvent | ConnectSessionCompletedEvent | ConversationMessageStatusChangedEvent | InquiryCreatedEvent | InquiryUpdatedEvent | ListingContentReviewStatusChangedEvent | ListingContractStatusChangedEvent | ListingCreatedEvent | ListingDeletedEvent | ListingIcalFeedChangedEvent | ListingReactivatedEvent | ListingSuspendedEvent | ListingUpdatedEvent | MigrationCompletedEvent | MigrationFailedEvent | PaymentCompletedEvent | PaymentRefundedEvent | PayoutCompletedEvent | RepullPingEvent | ReservationAlterationCreatedEvent | ReservationAlterationRespondedEvent | ReservationCancelledEvent | ReservationCardDeletedEvent | ReservationCardStatusChangedEvent | ReservationCardTokenizedEvent | ReservationCreatedEvent | ReservationMessageReactionEvent | ReservationMessageReadEvent | ReservationMessageReceivedEvent | ReservationMessageSentEvent | ReservationMessageUpdatedEvent | ReservationRequestCreatedEvent | ReservationRequestUpdatedEvent | ReservationThreadAssignedEvent | ReservationUpdatedEvent | ReviewCreatedEvent | ReviewRespondedEvent | Unset | UsageQuotaWarningEvent = UNSET
    request_headers: None | Unset | WebhookDeliveryDetailRequestHeadersType0 = UNSET
    status_code: int | None | Unset = UNSET
    response_headers: None | Unset | WebhookDeliveryDetailResponseHeadersType0 = UNSET
    response_body: None | str | Unset = UNSET
    response_time_ms: int | None | Unset = UNSET
    attempt: int | Unset = UNSET
    success: bool | Unset = UNSET
    error_message: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_calendar_access_changed_event import AccountCalendarAccessChangedEvent
        from ..models.account_card_vault_resumed_event import AccountCardVaultResumedEvent
        from ..models.account_card_vault_suspended_event import AccountCardVaultSuspendedEvent
        from ..models.account_created_event import AccountCreatedEvent
        from ..models.account_disconnected_event import AccountDisconnectedEvent
        from ..models.account_import_completed_event import AccountImportCompletedEvent
        from ..models.account_import_failed_event import AccountImportFailedEvent
        from ..models.account_import_started_event import AccountImportStartedEvent
        from ..models.account_notifications_missing_event import AccountNotificationsMissingEvent
        from ..models.account_units_added_event import AccountUnitsAddedEvent
        from ..models.ai_operation_completed_event import AiOperationCompletedEvent
        from ..models.ai_operation_failed_event import AiOperationFailedEvent
        from ..models.airbnb_optimize_opportunities_refreshed_event import AirbnbOptimizeOpportunitiesRefreshedEvent
        from ..models.airbnb_optimize_window_ended_event import AirbnbOptimizeWindowEndedEvent
        from ..models.airbnb_optimize_window_started_event import AirbnbOptimizeWindowStartedEvent
        from ..models.airbnb_seamless_entry_disconnected_event import AirbnbSeamlessEntryDisconnectedEvent
        from ..models.booking_unacknowledged_event import BookingUnacknowledgedEvent
        from ..models.channel_degraded_event import ChannelDegradedEvent
        from ..models.channel_sync_failed_event import ChannelSyncFailedEvent
        from ..models.connect_session_abandoned_event import ConnectSessionAbandonedEvent
        from ..models.connect_session_completed_event import ConnectSessionCompletedEvent
        from ..models.conversation_message_status_changed_event import ConversationMessageStatusChangedEvent
        from ..models.inquiry_created_event import InquiryCreatedEvent
        from ..models.inquiry_updated_event import InquiryUpdatedEvent
        from ..models.listing_content_review_status_changed_event import ListingContentReviewStatusChangedEvent
        from ..models.listing_contract_status_changed_event import ListingContractStatusChangedEvent
        from ..models.listing_created_event import ListingCreatedEvent
        from ..models.listing_deleted_event import ListingDeletedEvent
        from ..models.listing_ical_feed_changed_event import ListingIcalFeedChangedEvent
        from ..models.listing_reactivated_event import ListingReactivatedEvent
        from ..models.listing_suspended_event import ListingSuspendedEvent
        from ..models.listing_updated_event import ListingUpdatedEvent
        from ..models.migration_completed_event import MigrationCompletedEvent
        from ..models.migration_failed_event import MigrationFailedEvent
        from ..models.payment_completed_event import PaymentCompletedEvent
        from ..models.payment_refunded_event import PaymentRefundedEvent
        from ..models.payout_completed_event import PayoutCompletedEvent
        from ..models.repull_ping_event import RepullPingEvent
        from ..models.reservation_alteration_created_event import ReservationAlterationCreatedEvent
        from ..models.reservation_alteration_responded_event import ReservationAlterationRespondedEvent
        from ..models.reservation_cancelled_event import ReservationCancelledEvent
        from ..models.reservation_card_deleted_event import ReservationCardDeletedEvent
        from ..models.reservation_card_status_changed_event import ReservationCardStatusChangedEvent
        from ..models.reservation_card_tokenized_event import ReservationCardTokenizedEvent
        from ..models.reservation_created_event import ReservationCreatedEvent
        from ..models.reservation_message_reaction_event import ReservationMessageReactionEvent
        from ..models.reservation_message_read_event import ReservationMessageReadEvent
        from ..models.reservation_message_received_event import ReservationMessageReceivedEvent
        from ..models.reservation_message_sent_event import ReservationMessageSentEvent
        from ..models.reservation_message_updated_event import ReservationMessageUpdatedEvent
        from ..models.reservation_request_created_event import ReservationRequestCreatedEvent
        from ..models.reservation_request_updated_event import ReservationRequestUpdatedEvent
        from ..models.reservation_thread_assigned_event import ReservationThreadAssignedEvent
        from ..models.reservation_updated_event import ReservationUpdatedEvent
        from ..models.review_created_event import ReviewCreatedEvent
        from ..models.review_responded_event import ReviewRespondedEvent
        from ..models.usage_quota_warning_event import UsageQuotaWarningEvent
        from ..models.webhook_delivery_detail_request_headers_type_0 import WebhookDeliveryDetailRequestHeadersType0
        from ..models.webhook_delivery_detail_response_headers_type_0 import WebhookDeliveryDetailResponseHeadersType0
        id = self.id

        event_id = self.event_id

        event_type: str | Unset = UNSET
        if not isinstance(self.event_type, Unset):
            event_type = self.event_type.value


        payload: dict[str, Any] | Unset
        if isinstance(self.payload, Unset):
            payload = UNSET
        elif isinstance(self.payload, ReservationCreatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationUpdatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationCancelledEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationMessageReceivedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ConversationMessageStatusChangedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationMessageSentEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationMessageUpdatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationMessageReadEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationMessageReactionEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationAlterationCreatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationAlterationRespondedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationRequestCreatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationRequestUpdatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationCardStatusChangedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationCardTokenizedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationCardDeletedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountCardVaultSuspendedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountCardVaultResumedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, BookingUnacknowledgedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ChannelSyncFailedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ChannelDegradedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReservationThreadAssignedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, InquiryCreatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, InquiryUpdatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ListingCreatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ListingUpdatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ListingDeletedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ListingSuspendedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ListingReactivatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ListingIcalFeedChangedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ListingContentReviewStatusChangedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ListingContractStatusChangedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AirbnbOptimizeOpportunitiesRefreshedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AirbnbOptimizeWindowStartedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AirbnbOptimizeWindowEndedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AirbnbSeamlessEntryDisconnectedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountCreatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ConnectSessionCompletedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ConnectSessionAbandonedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountDisconnectedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountImportStartedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountImportCompletedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountImportFailedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountUnitsAddedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountCalendarAccessChangedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AccountNotificationsMissingEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReviewCreatedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, ReviewRespondedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AiOperationCompletedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, AiOperationFailedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, PaymentCompletedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, PaymentRefundedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, PayoutCompletedEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, RepullPingEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, UsageQuotaWarningEvent):
            payload = self.payload.to_dict()
        elif isinstance(self.payload, MigrationCompletedEvent):
            payload = self.payload.to_dict()
        else:
            payload = self.payload.to_dict()


        request_headers: dict[str, Any] | None | Unset
        if isinstance(self.request_headers, Unset):
            request_headers = UNSET
        elif isinstance(self.request_headers, WebhookDeliveryDetailRequestHeadersType0):
            request_headers = self.request_headers.to_dict()
        else:
            request_headers = self.request_headers

        status_code: int | None | Unset
        if isinstance(self.status_code, Unset):
            status_code = UNSET
        else:
            status_code = self.status_code

        response_headers: dict[str, Any] | None | Unset
        if isinstance(self.response_headers, Unset):
            response_headers = UNSET
        elif isinstance(self.response_headers, WebhookDeliveryDetailResponseHeadersType0):
            response_headers = self.response_headers.to_dict()
        else:
            response_headers = self.response_headers

        response_body: None | str | Unset
        if isinstance(self.response_body, Unset):
            response_body = UNSET
        else:
            response_body = self.response_body

        response_time_ms: int | None | Unset
        if isinstance(self.response_time_ms, Unset):
            response_time_ms = UNSET
        else:
            response_time_ms = self.response_time_ms

        attempt = self.attempt

        success = self.success

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if event_id is not UNSET:
            field_dict["eventId"] = event_id
        if event_type is not UNSET:
            field_dict["eventType"] = event_type
        if payload is not UNSET:
            field_dict["payload"] = payload
        if request_headers is not UNSET:
            field_dict["requestHeaders"] = request_headers
        if status_code is not UNSET:
            field_dict["statusCode"] = status_code
        if response_headers is not UNSET:
            field_dict["responseHeaders"] = response_headers
        if response_body is not UNSET:
            field_dict["responseBody"] = response_body
        if response_time_ms is not UNSET:
            field_dict["responseTimeMs"] = response_time_ms
        if attempt is not UNSET:
            field_dict["attempt"] = attempt
        if success is not UNSET:
            field_dict["success"] = success
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_calendar_access_changed_event import AccountCalendarAccessChangedEvent
        from ..models.account_card_vault_resumed_event import AccountCardVaultResumedEvent
        from ..models.account_card_vault_suspended_event import AccountCardVaultSuspendedEvent
        from ..models.account_created_event import AccountCreatedEvent
        from ..models.account_disconnected_event import AccountDisconnectedEvent
        from ..models.account_import_completed_event import AccountImportCompletedEvent
        from ..models.account_import_failed_event import AccountImportFailedEvent
        from ..models.account_import_started_event import AccountImportStartedEvent
        from ..models.account_notifications_missing_event import AccountNotificationsMissingEvent
        from ..models.account_units_added_event import AccountUnitsAddedEvent
        from ..models.ai_operation_completed_event import AiOperationCompletedEvent
        from ..models.ai_operation_failed_event import AiOperationFailedEvent
        from ..models.airbnb_optimize_opportunities_refreshed_event import AirbnbOptimizeOpportunitiesRefreshedEvent
        from ..models.airbnb_optimize_window_ended_event import AirbnbOptimizeWindowEndedEvent
        from ..models.airbnb_optimize_window_started_event import AirbnbOptimizeWindowStartedEvent
        from ..models.airbnb_seamless_entry_disconnected_event import AirbnbSeamlessEntryDisconnectedEvent
        from ..models.booking_unacknowledged_event import BookingUnacknowledgedEvent
        from ..models.channel_degraded_event import ChannelDegradedEvent
        from ..models.channel_sync_failed_event import ChannelSyncFailedEvent
        from ..models.connect_session_abandoned_event import ConnectSessionAbandonedEvent
        from ..models.connect_session_completed_event import ConnectSessionCompletedEvent
        from ..models.conversation_message_status_changed_event import ConversationMessageStatusChangedEvent
        from ..models.inquiry_created_event import InquiryCreatedEvent
        from ..models.inquiry_updated_event import InquiryUpdatedEvent
        from ..models.listing_content_review_status_changed_event import ListingContentReviewStatusChangedEvent
        from ..models.listing_contract_status_changed_event import ListingContractStatusChangedEvent
        from ..models.listing_created_event import ListingCreatedEvent
        from ..models.listing_deleted_event import ListingDeletedEvent
        from ..models.listing_ical_feed_changed_event import ListingIcalFeedChangedEvent
        from ..models.listing_reactivated_event import ListingReactivatedEvent
        from ..models.listing_suspended_event import ListingSuspendedEvent
        from ..models.listing_updated_event import ListingUpdatedEvent
        from ..models.migration_completed_event import MigrationCompletedEvent
        from ..models.migration_failed_event import MigrationFailedEvent
        from ..models.payment_completed_event import PaymentCompletedEvent
        from ..models.payment_refunded_event import PaymentRefundedEvent
        from ..models.payout_completed_event import PayoutCompletedEvent
        from ..models.repull_ping_event import RepullPingEvent
        from ..models.reservation_alteration_created_event import ReservationAlterationCreatedEvent
        from ..models.reservation_alteration_responded_event import ReservationAlterationRespondedEvent
        from ..models.reservation_cancelled_event import ReservationCancelledEvent
        from ..models.reservation_card_deleted_event import ReservationCardDeletedEvent
        from ..models.reservation_card_status_changed_event import ReservationCardStatusChangedEvent
        from ..models.reservation_card_tokenized_event import ReservationCardTokenizedEvent
        from ..models.reservation_created_event import ReservationCreatedEvent
        from ..models.reservation_message_reaction_event import ReservationMessageReactionEvent
        from ..models.reservation_message_read_event import ReservationMessageReadEvent
        from ..models.reservation_message_received_event import ReservationMessageReceivedEvent
        from ..models.reservation_message_sent_event import ReservationMessageSentEvent
        from ..models.reservation_message_updated_event import ReservationMessageUpdatedEvent
        from ..models.reservation_request_created_event import ReservationRequestCreatedEvent
        from ..models.reservation_request_updated_event import ReservationRequestUpdatedEvent
        from ..models.reservation_thread_assigned_event import ReservationThreadAssignedEvent
        from ..models.reservation_updated_event import ReservationUpdatedEvent
        from ..models.review_created_event import ReviewCreatedEvent
        from ..models.review_responded_event import ReviewRespondedEvent
        from ..models.usage_quota_warning_event import UsageQuotaWarningEvent
        from ..models.webhook_delivery_detail_request_headers_type_0 import WebhookDeliveryDetailRequestHeadersType0
        from ..models.webhook_delivery_detail_response_headers_type_0 import WebhookDeliveryDetailResponseHeadersType0
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        event_id = d.pop("eventId", UNSET)

        _event_type = d.pop("eventType", UNSET)
        event_type: WebhookEventType | Unset
        if isinstance(_event_type,  Unset):
            event_type = UNSET
        else:
            event_type = WebhookEventType(_event_type)




        def _parse_payload(data: object) -> AccountCalendarAccessChangedEvent | AccountCardVaultResumedEvent | AccountCardVaultSuspendedEvent | AccountCreatedEvent | AccountDisconnectedEvent | AccountImportCompletedEvent | AccountImportFailedEvent | AccountImportStartedEvent | AccountNotificationsMissingEvent | AccountUnitsAddedEvent | AiOperationCompletedEvent | AiOperationFailedEvent | AirbnbOptimizeOpportunitiesRefreshedEvent | AirbnbOptimizeWindowEndedEvent | AirbnbOptimizeWindowStartedEvent | AirbnbSeamlessEntryDisconnectedEvent | BookingUnacknowledgedEvent | ChannelDegradedEvent | ChannelSyncFailedEvent | ConnectSessionAbandonedEvent | ConnectSessionCompletedEvent | ConversationMessageStatusChangedEvent | InquiryCreatedEvent | InquiryUpdatedEvent | ListingContentReviewStatusChangedEvent | ListingContractStatusChangedEvent | ListingCreatedEvent | ListingDeletedEvent | ListingIcalFeedChangedEvent | ListingReactivatedEvent | ListingSuspendedEvent | ListingUpdatedEvent | MigrationCompletedEvent | MigrationFailedEvent | PaymentCompletedEvent | PaymentRefundedEvent | PayoutCompletedEvent | RepullPingEvent | ReservationAlterationCreatedEvent | ReservationAlterationRespondedEvent | ReservationCancelledEvent | ReservationCardDeletedEvent | ReservationCardStatusChangedEvent | ReservationCardTokenizedEvent | ReservationCreatedEvent | ReservationMessageReactionEvent | ReservationMessageReadEvent | ReservationMessageReceivedEvent | ReservationMessageSentEvent | ReservationMessageUpdatedEvent | ReservationRequestCreatedEvent | ReservationRequestUpdatedEvent | ReservationThreadAssignedEvent | ReservationUpdatedEvent | ReviewCreatedEvent | ReviewRespondedEvent | Unset | UsageQuotaWarningEvent:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_0 = ReservationCreatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_1 = ReservationUpdatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_2 = ReservationCancelledEvent.from_dict(data)



                return componentsschemas_webhook_event_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_3 = ReservationMessageReceivedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_4 = ConversationMessageStatusChangedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_5 = ReservationMessageSentEvent.from_dict(data)



                return componentsschemas_webhook_event_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_6 = ReservationMessageUpdatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_7 = ReservationMessageReadEvent.from_dict(data)



                return componentsschemas_webhook_event_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_8 = ReservationMessageReactionEvent.from_dict(data)



                return componentsschemas_webhook_event_type_8
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_9 = ReservationAlterationCreatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_9
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_10 = ReservationAlterationRespondedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_10
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_11 = ReservationRequestCreatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_11
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_12 = ReservationRequestUpdatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_12
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_13 = ReservationCardStatusChangedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_13
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_14 = ReservationCardTokenizedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_14
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_15 = ReservationCardDeletedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_15
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_16 = AccountCardVaultSuspendedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_16
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_17 = AccountCardVaultResumedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_17
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_18 = BookingUnacknowledgedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_18
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_19 = ChannelSyncFailedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_19
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_20 = ChannelDegradedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_20
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_21 = ReservationThreadAssignedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_21
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_22 = InquiryCreatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_22
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_23 = InquiryUpdatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_23
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_24 = ListingCreatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_24
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_25 = ListingUpdatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_25
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_26 = ListingDeletedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_26
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_27 = ListingSuspendedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_27
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_28 = ListingReactivatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_28
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_29 = ListingIcalFeedChangedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_29
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_30 = ListingContentReviewStatusChangedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_30
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_31 = ListingContractStatusChangedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_31
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_32 = AirbnbOptimizeOpportunitiesRefreshedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_32
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_33 = AirbnbOptimizeWindowStartedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_33
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_34 = AirbnbOptimizeWindowEndedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_34
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_35 = AirbnbSeamlessEntryDisconnectedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_35
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_36 = AccountCreatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_36
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_37 = ConnectSessionCompletedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_37
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_38 = ConnectSessionAbandonedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_38
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_39 = AccountDisconnectedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_39
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_40 = AccountImportStartedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_40
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_41 = AccountImportCompletedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_41
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_42 = AccountImportFailedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_42
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_43 = AccountUnitsAddedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_43
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_44 = AccountCalendarAccessChangedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_44
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_45 = AccountNotificationsMissingEvent.from_dict(data)



                return componentsschemas_webhook_event_type_45
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_46 = ReviewCreatedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_46
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_47 = ReviewRespondedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_47
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_48 = AiOperationCompletedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_48
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_49 = AiOperationFailedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_49
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_50 = PaymentCompletedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_50
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_51 = PaymentRefundedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_51
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_52 = PayoutCompletedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_52
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_53 = RepullPingEvent.from_dict(data)



                return componentsschemas_webhook_event_type_53
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_54 = UsageQuotaWarningEvent.from_dict(data)



                return componentsschemas_webhook_event_type_54
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_webhook_event_type_55 = MigrationCompletedEvent.from_dict(data)



                return componentsschemas_webhook_event_type_55
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_webhook_event_type_56 = MigrationFailedEvent.from_dict(data)



            return componentsschemas_webhook_event_type_56

        payload = _parse_payload(d.pop("payload", UNSET))


        def _parse_request_headers(data: object) -> None | Unset | WebhookDeliveryDetailRequestHeadersType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                request_headers_type_0 = WebhookDeliveryDetailRequestHeadersType0.from_dict(data)



                return request_headers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookDeliveryDetailRequestHeadersType0, data)

        request_headers = _parse_request_headers(d.pop("requestHeaders", UNSET))


        def _parse_status_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        status_code = _parse_status_code(d.pop("statusCode", UNSET))


        def _parse_response_headers(data: object) -> None | Unset | WebhookDeliveryDetailResponseHeadersType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                response_headers_type_0 = WebhookDeliveryDetailResponseHeadersType0.from_dict(data)



                return response_headers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookDeliveryDetailResponseHeadersType0, data)

        response_headers = _parse_response_headers(d.pop("responseHeaders", UNSET))


        def _parse_response_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        response_body = _parse_response_body(d.pop("responseBody", UNSET))


        def _parse_response_time_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        response_time_ms = _parse_response_time_ms(d.pop("responseTimeMs", UNSET))


        attempt = d.pop("attempt", UNSET)

        success = d.pop("success", UNSET)

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)




        webhook_delivery_detail = cls(
            id=id,
            event_id=event_id,
            event_type=event_type,
            payload=payload,
            request_headers=request_headers,
            status_code=status_code,
            response_headers=response_headers,
            response_body=response_body,
            response_time_ms=response_time_ms,
            attempt=attempt,
            success=success,
            error_message=error_message,
            created_at=created_at,
        )


        webhook_delivery_detail.additional_properties = d
        return webhook_delivery_detail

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
